---
name: interview-prep
description: Prepare the user for an interview for a specific job, covering likely technical and behavioural questions, STAR stories built from their real experience, answers for their skill gaps, and questions to ask the interviewer. Use when the user has an interview coming up, asks to practise, or wants likely interview questions for a role.
---

# Interview prep

## Steps

1. Get the job description and the resume. Ask which stage it is (recruiter screen, technical, system design, behavioural, final) and when it is.
2. Run `hireready match <resume> <job> --format json` if available, to see strengths and gaps.
3. Produce a prep sheet:
   - **Top 5 likely technical questions** from the job's required skills, each with what a strong answer covers (2–3 bullets, not a script).
   - **Top 5 behavioural questions** suited to the role and seniority (conflict, failure, ownership, ambiguity, influence).
   - **STAR stories:** draft 3–4 Situation / Task / Action / Result stories from the user's *real* resume bullets, each mapped to the questions it answers. Leave `[placeholders]` for details only the user knows, and ask for them.
   - **Gap answers:** for each missing required skill, an honest answer pattern: "I haven't used X in production; I've used Y, which solves the same problem by…, and here's how I'd ramp up."
   - **"Tell me about yourself":** a 60-second version (present → past → why this role).
   - **5 questions to ask them**, specific to the posting.
4. Offer **mock interview mode**: ask one question at a time, wait for the user's answer, then give brief feedback (structure, specificity, missing result) before the next question.

## Rules

- Stories must come from the user's actual experience. Don't invent projects or outcomes.
- Keep model answers as bullet outlines so the user sounds like themselves, not a script.
