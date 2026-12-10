---
name: job-match
description: Score how well the user's resume matches a specific job description, list missing required and preferred skills, and give a prioritised plan. Use when the user shares a job posting (text, file or link they pasted) and asks "am I a fit", "should I apply", "how do I match", or wants a match score.
---

# Job match

Give the user an honest, specific read on how well their resume fits one job, and what to do about the gaps.

## Inputs

1. **Resume**: a file path (.pdf, .docx, .md, .txt) or pasted text. If none, ask for it.
2. **Job description**: pasted text or a file. If the user only gives a URL and you can't fetch it, ask them to paste the posting.

Save pasted text to temporary files (e.g. `resume.txt`, `job.txt`) so the CLI can read them.

## Steps

1. Run the scorer if it is available:
   ```bash
   hireready match resume.pdf job.txt --format json
   ```
   If `hireready` isn't installed, offer `pip install hireready` (Python 3.10+). If the user declines or can't install, do the same analysis yourself: list the job's required vs preferred skills, mark each as found / missing in the resume, and estimate a score with the same weights (70% required, 20% preferred, 10% experience, degree and title).
2. Read the JSON and explain it in plain language:
   - **Score and grade**, plus one sentence on what it means. Above 70 is a strong keyword match; under 50 means the resume as written will likely be filtered out for this role.
   - **Required skills missing**, most important first.
   - **Preferred skills missing**.
   - **Experience and degree** checks.
3. **Sort every gap into one of three buckets.** Ask the user when you can't tell from the resume:
   - *Have it, not written down*: they can add it truthfully. This is usually most of the gap.
   - *Have something adjacent* (e.g. GitLab CI when the job says GitHub Actions): mention the real tool and the transferable concept. Never rename it.
   - *Don't have it*: say so plainly. Suggest a small project or course only if the skill is central to the role.
4. Give a verdict: **apply now**, **apply after tailoring** (most common), or **stretch role**, with one sentence of reasoning.
5. Offer the next step: the `tailor-resume` skill for this job, or `cover-letter`.

## Rules

- **Never suggest adding a skill, title, employer, date or metric the user doesn't have.** Keyword-stuffing false claims can get offers rescinded.
- The score is keyword coverage, not a prediction of the hiring decision. Say this once, briefly.
- Keep the answer scannable: score first, then three short lists, then the verdict.
