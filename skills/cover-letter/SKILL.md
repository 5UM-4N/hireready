---
name: cover-letter
description: Write a short, specific cover letter for one job using only facts from the user's resume and the job description. Use when the user asks for a cover letter, motivation letter, or "why do you want to work here" message for a specific job.
---

# Cover letter

## Steps

1. Get the resume and the job description. Run `hireready match <resume> <job> --format json` if available, to find the strongest overlapping skills.
2. Ask **one** optional question: "Is there a reason this company or role appeals to you (product you use, mission, team, location)?" If they skip it, use what the posting itself says about the company, and never invent a personal story.
3. Write **250–350 words** in four short paragraphs:
   1. **Hook:** the role, plus one specific reason they fit, backed by a real achievement.
   2. **Proof:** two achievements from the resume that map to the job's top requirements, with real numbers.
   3. **Why them:** connect to something concrete from the posting (product, scale, domain, mission).
   4. **Close:** a short, confident call to action. No begging.
4. **Tone:** plain, direct, specific. Avoid "I am writing to express my interest", "passionate", "team player", "perfect fit" and "dynamic".
5. Use the hiring manager's name only if it appears in the posting or the user provides it; otherwise use "Dear Hiring Team,".
6. Output the letter, then a one-line note listing anything the user should verify or personalise.

## Rules

- Every claim must trace back to the resume or to something the user said. No invented metrics, projects or enthusiasm stories.
- One page maximum. If the posting asks for specific questions to be answered, answer those instead of using this template.
