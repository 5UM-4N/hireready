# Contributing to hireready

Thanks for helping job seekers! Contributions of every size are welcome, and many need no coding at all.

## Easiest: add a skill to the lexicon (no coding)

Edit [`src/hireready/data/skills.json`](src/hireready/data/skills.json) and add one entry:

```json
"Snowflake": {"category": "database", "aliases": ["snowflake db"]},
```

- Use the most common official spelling as the name.
- Aliases are other ways people write it (`k8s` for Kubernetes). Each alias may belong to only one skill; a test checks this.
- If the word is also normal English (like "Swift" or "Spring"), add it to the `case_sensitive` list so "swift response" isn't matched.

## Setup for code changes

```bash
git clone https://github.com/<you>/hireready && cd hireready
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest && ruff check src tests
```

## Ideas

- New ATS checks in `src/hireready/ats.py` (one function call each, plus a test)
- Better required/preferred detection for unusual job posting layouts (`jobdesc.py`)
- Support for job descriptions in other languages
- New Claude Code skills in `skills/<name>/SKILL.md` (e.g. LinkedIn profile review, salary negotiation prep)

## Rules

- **Never commit real resumes or personal data.** Use fictional examples like `examples/resume_sample.md`.
- Skills must keep the honesty rules: no invented skills, dates, employers or numbers.
- Keep PRs small and focused; CI must pass on Python 3.10–3.13.

Be kind. Many people using this are in a stressful job search.
