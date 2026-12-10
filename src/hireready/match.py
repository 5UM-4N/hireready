"""Score how well a resume matches a job description.

The score is a transparent keyword-coverage estimate, not a prediction of
whether a recruiter or a specific ATS will pass you:

* 70 points: required skills found in the resume
* 20 points: preferred skills found
* 10 points: other signals (years of experience, degree, title words, keywords)
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional

from .jobdesc import JobDescription, parse_job_description
from .skills import category_of, find_skills

MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), start=1)}
_DATE = r"(?:(?P<m{n}>jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+)?(?P<y{n}>(?:19|20)\d{{2}})"
RANGE = re.compile(
    _DATE.format(n=1) + r"\s*(?:-|–|—|to)\s*(?:" + _DATE.format(n=2) + r"|(?P<present>present|current|now|today))",
    re.IGNORECASE,
)


@dataclass
class MatchReport:
    score: int
    grade: str
    required_found: List[str]
    required_missing: List[str]
    preferred_found: List[str]
    preferred_missing: List[str]
    keywords_found: List[str]
    keywords_missing: List[str]
    jd_years: Optional[int]
    resume_years: Optional[float]
    degree_required: Optional[str]
    degree_found: bool
    title: Optional[str]
    title_words_found: List[str]
    resume_only_skills: List[str]
    tips: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        return self.__dict__.copy()


def estimate_years(resume_text: str, today: Optional[date] = None) -> Optional[float]:
    """Estimate total experience from date ranges, merging overlaps."""
    today = today or date.today()
    spans = []
    for m in RANGE.finditer(resume_text):
        y1 = int(m.group("y1"))
        m1 = MONTHS.get((m.group("m1") or "jan")[:3].lower(), 1)
        if m.group("present"):
            y2, m2 = today.year, today.month
        else:
            y2 = int(m.group("y2"))
            m2 = MONTHS.get((m.group("m2") or "dec")[:3].lower(), 12)
        start, end = y1 * 12 + m1, y2 * 12 + m2
        if 0 <= end - start <= 50 * 12:
            spans.append((start, end))
    if not spans:
        return None
    spans.sort()
    total, cur_s, cur_e = 0, *spans[0]
    for s, e in spans[1:]:
        if s <= cur_e:
            cur_e = max(cur_e, e)
        else:
            total += cur_e - cur_s
            cur_s, cur_e = s, e
    total += cur_e - cur_s
    return round(total / 12, 1)


def _grade(score: int) -> str:
    return "A" if score >= 85 else "B" if score >= 70 else "C" if score >= 55 else "D" if score >= 40 else "F"


def match(resume_text: str, jd_text: str, today: Optional[date] = None) -> MatchReport:
    jd: JobDescription = parse_job_description(jd_text)
    resume_skills = find_skills(resume_text)
    rl = resume_text.lower()

    req = sorted(jd.required, key=lambda s: (-jd.required[s], s))
    pref = sorted(jd.preferred, key=lambda s: (-jd.preferred[s], s))
    req_found = [s for s in req if s in resume_skills]
    req_missing = [s for s in req if s not in resume_skills]
    pref_found = [s for s in pref if s in resume_skills]
    pref_missing = [s for s in pref if s not in resume_skills]
    kw_found = [k for k in jd.keywords if re.search(rf"\b{re.escape(k)}\b", resume_text, re.IGNORECASE)]
    kw_missing = [k for k in jd.keywords if k not in kw_found]

    years = estimate_years(resume_text, today)
    degree_found = bool(re.search(r"\b(bachelor|master|ph\.?d|b\.?tech|m\.?tech|b\.?s\b|m\.?s\b|mba|b\.?e\b|"
                                  r"degree|university|college)\b", rl))
    title_words = []
    if jd.title:
        for w in re.findall(r"[A-Za-z][A-Za-z+#.]+", jd.title):
            if len(w) > 2 and w.lower() not in {"senior", "junior", "and", "the", "for", "with"} \
                    and w.lower() in rl:
                title_words.append(w)

    # Weighted coverage; required skills mentioned more often in the JD weigh more.
    def coverage(found: List[str], allskills: Dict[str, int]) -> Optional[float]:
        if not allskills:
            return None
        total = sum(min(v, 3) for v in allskills.values())
        return sum(min(allskills[s], 3) for s in found) / total

    req_cov = coverage(req_found, jd.required)
    pref_cov = coverage(pref_found, jd.preferred)
    signals = []
    if jd.min_years is not None and years is not None:
        signals.append(min(years / jd.min_years, 1.0))
    if jd.degree:
        signals.append(1.0 if degree_found else 0.0)
    if jd.title:
        tw = [w for w in re.findall(r"[A-Za-z][A-Za-z+#.]+", jd.title) if len(w) > 2]
        signals.append(len(title_words) / max(len(tw), 1))
    if jd.keywords:
        signals.append(len(kw_found) / len(jd.keywords))
    sig = sum(signals) / len(signals) if signals else None

    parts = [(70, req_cov), (20, pref_cov), (10, sig)]
    weight = sum(w for w, v in parts if v is not None)
    score = round(sum(w * v for w, v in parts if v is not None) / weight * 100) if weight else 0

    tips: List[str] = []
    if req_missing:
        tips.append("Required skills missing from your resume: " + ", ".join(req_missing[:8]) +
                    ". Add the ones you genuinely have, in the words the posting uses.")
    if pref_missing:
        tips.append("Preferred skills you could mention if true: " + ", ".join(pref_missing[:6]) + ".")
    if jd.min_years and years is not None and years < jd.min_years:
        tips.append(f"The posting asks for {jd.min_years}+ years; your dated experience adds up to about {years}. "
                    "Include relevant projects, internships or freelance work with dates.")
    if jd.min_years and years is None:
        tips.append("No date ranges found (e.g. 'Jan 2022 – Present'). ATS systems use them to calculate experience.")
    if jd.title and not title_words:
        tips.append(f"Your resume doesn't mention the job title '{jd.title}'. If it fits, use it in your summary.")
    if not tips:
        tips.append("Strong keyword match. Focus on quantified achievements and tailoring your summary.")

    resume_only = sorted((s for s in resume_skills if s not in jd.all_skills),
                         key=lambda s: (category_of(s), s))
    return MatchReport(
        score=score, grade=_grade(score),
        required_found=req_found, required_missing=req_missing,
        preferred_found=pref_found, preferred_missing=pref_missing,
        keywords_found=kw_found, keywords_missing=kw_missing,
        jd_years=jd.min_years, resume_years=years,
        degree_required=jd.degree, degree_found=degree_found,
        title=jd.title, title_words_found=title_words,
        resume_only_skills=resume_only, tips=tips,
    )
