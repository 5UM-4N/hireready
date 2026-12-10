"""Terminal, Markdown and JSON rendering."""

from __future__ import annotations

import json
import os
import sys
from typing import List

from .ats import AtsReport
from .bullets import BulletFinding
from .match import MatchReport


def _color_on() -> bool:
    return sys.stdout.isatty() and not os.environ.get("NO_COLOR") and os.environ.get("TERM") != "dumb"


def c(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if _color_on() else text


GREEN, RED, YELLOW, BOLD, DIM, CYAN = "32", "31", "33", "1", "2", "36"


def bar(score: int, width: int = 24) -> str:
    filled = round(score / 100 * width)
    color = GREEN if score >= 70 else YELLOW if score >= 50 else RED
    return c("█" * filled, color) + c("░" * (width - filled), DIM)


def _list(items: List[str], color: str, mark: str) -> str:
    return "  ".join(c(f"{mark} {i}", color) for i in items) if items else c("—", DIM)


def _frac(found: List[str], missing: List[str]) -> str:
    return f"{len(found)}/{len(found) + len(missing)}"


def match_text(r: MatchReport) -> str:
    out = [
        "",
        c("  JOB MATCH", BOLD) + (f"  ·  {r.title}" if r.title else ""),
        f"  {bar(r.score)}  {c(str(r.score), BOLD)}/100  grade {c(r.grade, BOLD)}",
        "",
        c("  Required skills", BOLD) + c("  " + _frac(r.required_found, r.required_missing), DIM),
        "    " + _list(r.required_found, GREEN, "✓"),
        "    " + _list(r.required_missing, RED, "✗") if r.required_missing else "",
        c("  Preferred skills", BOLD) + c("  " + _frac(r.preferred_found, r.preferred_missing), DIM),
        "    " + _list(r.preferred_found, GREEN, "✓"),
        "    " + _list(r.preferred_missing, YELLOW, "○") if r.preferred_missing else "",
    ]
    facts = []
    if r.jd_years:
        yrs = "?" if r.resume_years is None else r.resume_years
        ok = r.resume_years is not None and r.resume_years >= r.jd_years
        facts.append(c(f"{'✓' if ok else '✗'} experience {yrs} / {r.jd_years}+ yrs", GREEN if ok else RED))
    if r.degree_required:
        facts.append(c(f"{'✓' if r.degree_found else '✗'} degree", GREEN if r.degree_found else RED))
    if r.keywords_missing:
        facts.append(c("other keywords to consider: " + ", ".join(r.keywords_missing), YELLOW))
    if facts:
        out += [c("  Other signals", BOLD), "    " + "   ".join(facts)]
    out += ["", c("  What to do next", BOLD)] + [f"    → {t}" for t in r.tips] + [""]
    return "\n".join(line for line in out if line != "")  + "\n"


def match_markdown(r: MatchReport) -> str:
    lines = [f"## Job match: {r.score}/100 (grade {r.grade})" + (f" — {r.title}" if r.title else ""), ""]
    lines += [f"**Required skills ({_frac(r.required_found, r.required_missing)})**", ""]
    lines += [f"- ✅ {s}" for s in r.required_found] + [f"- ❌ {s}" for s in r.required_missing] + [""]
    lines += [f"**Preferred skills ({_frac(r.preferred_found, r.preferred_missing)})**", ""]
    lines += [f"- ✅ {s}" for s in r.preferred_found] + [f"- ⚪ {s}" for s in r.preferred_missing] + [""]
    lines += ["**Next steps**", ""] + [f"- {t}" for t in r.tips]
    return "\n".join(lines) + "\n"


def ats_text(r: AtsReport) -> str:
    out = ["", c("  ATS READABILITY", BOLD), f"  {bar(r.score)}  {c(str(r.score), BOLD)}/100", ""]
    order = {"high": 0, "medium": 1, "low": 2}
    for chk in sorted(r.checks, key=lambda x: (x.passed, order[x.severity])):
        if chk.passed:
            out.append("  " + c("✓", GREEN) + " " + chk.message)
        else:
            col = RED if chk.severity == "high" else YELLOW
            out.append("  " + c("✗", col) + " " + chk.message + c(f"  [{chk.severity}]", DIM))
            if chk.fix:
                out.append("      " + c("→ " + chk.fix, CYAN))
    out.append("")
    return "\n".join(out) + "\n"


def ats_markdown(r: AtsReport) -> str:
    lines = [f"## ATS readability: {r.score}/100", ""]
    for chk in r.checks:
        fix = f" — *{chk.fix}*" if not chk.passed and chk.fix else ""
        lines.append(f"- {'✅' if chk.passed else '❌'} {chk.message}{fix}")
    return "\n".join(lines) + "\n"


def bullets_text(findings: List[BulletFinding]) -> str:
    if not findings:
        return "\n  No bullet points found. Start lines with '-' or '•' under each role.\n\n"
    weak = [f for f in findings if not f.ok]
    out = ["", c("  BULLET REVIEW", BOLD) + c(f"  {len(findings) - len(weak)}/{len(findings)} strong", DIM), ""]
    for f in findings:
        if f.ok:
            out.append("  " + c("✓", GREEN) + c(f" L{f.line} ", DIM) + f.text)
            continue
        out.append("  " + c("✗", YELLOW) + c(f" L{f.line} ", DIM) + f.text)
        out.append("      " + c("issues: " + "; ".join(f.issues), YELLOW))
        for s in f.suggestions:
            out.append("      " + c("→ " + s, CYAN))
    out.append("")
    return "\n".join(out) + "\n"


def to_json(obj) -> str:
    return json.dumps(obj, indent=2, default=str)
