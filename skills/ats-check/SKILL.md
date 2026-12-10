---
name: ats-check
description: Check whether applicant tracking systems (ATS) can read the user's resume and fix formatting and content problems such as tables, columns, missing contact info, non-standard headings, missing dates, weak or unquantified bullets. Use when the user asks if their resume is ATS-friendly, why they get no callbacks, or to review resume formatting.
---

# ATS check

## Steps

1. Get the resume file. A .docx or .pdf is best, because layout problems (tables, text boxes, columns) can only be detected from the file, not from pasted text.
2. Run:
   ```bash
   hireready ats <resume-file> --format json
   ```
   If the CLI isn't available, review the resume manually against the checklist below.
3. Report the score, then the **failed checks grouped by severity** (high first). For each one, give the concrete fix in one line.
4. Offer to apply the fixes. When editing:
   - Move contact details out of headers/footers into the first lines of the body.
   - Replace tables, text boxes and multi-column layouts with plain single-column text.
   - Rename sections to standard headings: SUMMARY, EXPERIENCE, EDUCATION, SKILLS, PROJECTS, CERTIFICATIONS.
   - Add date ranges to every role and use one date format throughout.
   - Remove photos, icons, skill bars and charts.
   - Rewrite weak bullets (see the `bullet-rewriter` skill). Don't invent numbers; use `[placeholders]` and ask.
5. Re-run `hireready ats` on the fixed version and show the new score.

## Checklist (manual fallback)

- Email and phone near the top, in the body
- Standard section headings
- Date ranges on every role, one format
- Single column; no tables, text boxes or images
- About 400–800 words; 2 pages maximum
- Bullets begin with action verbs, and at least half include a number
- No first-person pronouns or clichés ("team player", "hard-working")
- A text-based PDF or .docx (not a scanned image); descriptive file name

## Note

No ATS vendor publishes its parser. These checks reflect common, widely-agreed guidance. Present the score as a checklist, not a guarantee.
