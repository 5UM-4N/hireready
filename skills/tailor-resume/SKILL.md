---
name: tailor-resume
description: Rewrite the user's resume for one specific job description, truthfully, so it passes ATS keyword filters and reads well to recruiters, then show the before/after match score. Use when the user asks to tailor, customise, optimise or rewrite their resume for a job, or says "make my resume fit this job".
---

# Tailor resume

Produce a version of the user's resume aimed at one job. It must contain only true information from the original resume or from what the user confirms in this conversation.

## Steps

1. **Get the inputs.** You need the resume (file or text) and the job description. Ask for whichever is missing.
2. **Baseline.** Run `hireready match <resume> <job> --format json` (or do the analysis manually if the CLI isn't available) and note the score and missing skills.
3. **Close gaps truthfully.** For each missing required skill, check whether the resume already shows it in other words. If you're unsure whether the user has it, ask in one batched question, for example: "The job asks for Kubernetes, Redis and Terraform. Have you used any of these? Even in a side project counts." Only add what they confirm.
4. **Rewrite**, keeping the user's real history:
   - **Summary** (2–3 lines): use the job title if it honestly fits, years of experience, and the 3–4 strongest overlapping skills.
   - **Skills section**: put matching skills first and use the posting's exact wording ("PostgreSQL", not "Postgres"). Keep the skills they really have.
   - **Bullets**: reorder so the most relevant ones come first under each role. Rewrite weak bullets as *action verb + what + measurable result*. Where a number is unknown, write a placeholder like `[X%]` and ask the user to fill it in. **Never invent metrics.**
   - Mirror the posting's terms where they describe the same real work (e.g. "event streaming" if they used Kafka).
   - Remove or shorten content irrelevant to this role, but don't delete roles; gaps raise questions.
5. **Keep it ATS-safe:** single column, standard headings (SUMMARY, EXPERIENCE, EDUCATION, SKILLS), no tables, text boxes, icons or photos, and dates on every role (e.g. "Mar 2021 – Present").
6. **Verify.** Save the new version (e.g. `resume-<company>.md`) and run `hireready scan resume-<company>.md job.txt`. Report the before → after match score and the remaining ATS issues.
7. **Hand over:** the tailored resume, a short change log ("Moved X up, added Y which you confirmed, reworded Z"), and any `[placeholders]` the user still needs to fill. Offer to produce .docx if they need it.

## Hard rules

- No fabricated skills, employers, titles, dates, degrees, certifications or numbers. If the score stays low after truthful edits, say so and explain why. That's useful information, not a failure.
- Don't copy whole sentences from the job description into the resume. Recruiters notice.
- Keep the user's voice and real level of seniority; don't inflate "helped" into "led".
