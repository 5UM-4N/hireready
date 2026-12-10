"""Find skills in text using the bundled lexicon (``data/skills.json``).

Each canonical skill has aliases ("k8s" -> Kubernetes, "React.js" -> React).
Short or ambiguous terms such as "Go", "R", "Swift" or "Spring" are listed as
case-sensitive in the lexicon so "go to market" isn't read as the Go language.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import lru_cache
from importlib import resources
from typing import Dict, List, Pattern, Tuple

# A skill term must not be glued to other word characters. "+", "#" and "." are
# treated as word characters so "C" doesn't match inside "C++" or "C#".
_BEFORE = r"(?<![A-Za-z0-9+#])"
_AFTER = r"(?![A-Za-z0-9+#]|\.[A-Za-z0-9])"
# Single letters ("C", "R") and "Go" also must not be followed by "-", "&" or "/"
# ("C-suite", "R&D", "Go-to-market", "C/C++" is handled by the C++ term).
_AFTER_STRICT = r"(?![A-Za-z0-9+#\-&/']|\.[A-Za-z0-9])"


@dataclass(frozen=True)
class Skill:
    name: str
    category: str
    aliases: Tuple[str, ...]


@lru_cache(maxsize=1)
def lexicon() -> Dict[str, Skill]:
    raw = json.loads(resources.files("hireready").joinpath("data/skills.json").read_text(encoding="utf-8"))
    return {
        name: Skill(name, spec.get("category", "other"), tuple(spec.get("aliases", [])))
        for name, spec in raw["skills"].items()
    }


@lru_cache(maxsize=1)
def _case_sensitive() -> Dict[str, str]:
    raw = json.loads(resources.files("hireready").joinpath("data/skills.json").read_text(encoding="utf-8"))
    return {t.lower(): t for t in raw.get("case_sensitive", [])}


@lru_cache(maxsize=1)
def _patterns() -> List[Tuple[str, Pattern[str]]]:
    cs = _case_sensitive()
    out: List[Tuple[str, Pattern[str]]] = []
    for skill in lexicon().values():
        insensitive, sensitive = [], []
        for term in (skill.name, *skill.aliases):
            exact = cs.get(term.lower())
            (sensitive if exact else insensitive).append(exact or term)
        for terms, flags in ((insensitive, re.IGNORECASE), (sensitive, 0)):
            if not terms:
                continue
            # Longest first so "Spring Boot" wins over "Spring".
            parts = []
            for t in sorted(set(terms), key=len, reverse=True):
                after = _AFTER_STRICT if len(t) <= 2 else _AFTER
                body = re.escape(t).replace(r"\ ", r"[\s\-]+")
                parts.append(f"{_BEFORE}{body}{after}")
            out.append((skill.name, re.compile("|".join(parts), flags)))
    return out


def find_skills(text: str) -> Dict[str, int]:
    """Return canonical skill name -> number of mentions in ``text``."""
    found: Dict[str, int] = {}
    for name, pattern in _patterns():
        n = len(pattern.findall(text))
        if n:
            found[name] = found.get(name, 0) + n
    return found


def category_of(name: str) -> str:
    s = lexicon().get(name)
    return s.category if s else "other"
