"""Analyse resume bullet points: weak openers, missing numbers, pronouns,
filler, and length. Each finding comes with a concrete suggestion."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List

BULLET = re.compile(r"^\s*(?:[-•*▪●◦‣–]|\d+[.)])\s+(.*\S)\s*$")

WEAK_OPENERS = {
    "responsible for": "Led / Owned / Ran",
    "worked on": "Built / Delivered / Implemented",
    "helped": "Drove / Enabled / Contributed to (and say what changed)",
    "helped with": "Drove / Enabled / Contributed to (and say what changed)",
    "assisted": "Supported / Partnered with ... to deliver",
    "assisted with": "Supported / Partnered with ... to deliver",
    "involved in": "Built / Delivered / Led",
    "participated in": "Contributed to / Delivered",
    "tasked with": "Owned / Delivered",
    "duties included": "Start with what you achieved instead",
    "in charge of": "Led / Managed",
    "handled": "Managed / Resolved / Processed (with a number)",
    "did": "Use a specific verb",
    "was part of": "Contributed to / Built",
    "worked with": "Partnered with / Collaborated with ... to",
}

STRONG_VERBS = set("""
accelerated achieved automated architected built championed consolidated created cut decreased delivered deployed
designed developed drove eliminated engineered established expanded generated grew implemented improved increased
initiated introduced launched led managed mentored migrated modernized negotiated optimized orchestrated owned
pioneered produced reduced redesigned refactored resolved revamped saved scaled shipped simplified spearheaded
streamlined trained transformed upgraded won wrote analyzed authored coordinated configured debugged documented
integrated maintained monitored partnered planned prototyped published raised secured tested validated
""".split())

FILLER = ["various", "several", "etc", "a lot of", "lots of", "successfully", "very", "really",
          "multiple tasks", "day-to-day", "on a daily basis", "as needed"]
PRONOUNS = re.compile(r"\b(I|me|my|we|our)\b")
METRIC = re.compile(r"\d|%|\$|€|£|₹|\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|"
                    r"billion|double[ds]?|triple[ds]?|half)\b", re.IGNORECASE)


@dataclass
class BulletFinding:
    line: int
    text: str
    issues: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.issues


def extract_bullets(text: str) -> List[tuple]:
    out = []
    for i, line in enumerate(text.splitlines(), start=1):
        m = BULLET.match(line)
        if m and len(m.group(1).split()) >= 3:
            out.append((i, m.group(1)))
    return out


def analyse_bullet(line_no: int, text: str) -> BulletFinding:
    f = BulletFinding(line=line_no, text=text)
    low = text.lower().strip()
    words = text.split()

    for weak, better in sorted(WEAK_OPENERS.items(), key=lambda kv: -len(kv[0])):
        if low.startswith(weak + " ") or low == weak:
            f.issues.append(f"weak opener '{weak}'")
            f.suggestions.append(f"Start with an action verb: {better}.")
            break
    else:
        first = re.sub(r"[^a-z]", "", words[0].lower()) if words else ""
        if first and first not in STRONG_VERBS and not first.endswith("ed") and first not in {"lead", "own", "build"}:
            f.issues.append("doesn't start with an action verb")
            f.suggestions.append("Lead with what you did, e.g. 'Built…', 'Reduced…', 'Launched…'.")

    if not METRIC.search(text):
        f.issues.append("no number or measurable result")
        f.suggestions.append("Add scale or impact: how many, how much, how fast, % change, $ saved, users served.")

    if PRONOUNS.search(text):
        f.issues.append("uses first-person pronouns")
        f.suggestions.append("Drop 'I/my/we': resumes are written in implied first person.")

    found_filler = [w for w in FILLER if re.search(rf"\b{re.escape(w)}\b", low)]
    if found_filler:
        f.issues.append("filler words: " + ", ".join(found_filler))
        f.suggestions.append("Replace vague words with specifics.")

    if len(words) > 35:
        f.issues.append(f"long ({len(words)} words)")
        f.suggestions.append("Keep bullets to 1–2 lines (under ~30 words). Split or trim.")
    elif len(words) < 5:
        f.issues.append("very short")
        f.suggestions.append("Say what you did and the result it produced.")
    return f


def analyse_bullets(text: str) -> List[BulletFinding]:
    return [analyse_bullet(n, t) for n, t in extract_bullets(text)]
