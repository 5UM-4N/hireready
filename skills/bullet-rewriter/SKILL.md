---
name: bullet-rewriter
description: Rewrite resume bullet points into strong, quantified achievement statements without inventing facts. Use when the user asks to improve, strengthen or rewrite resume bullets, experience descriptions, or "make this sound better".
---

# Bullet rewriter

## Steps

1. Get the bullets (a resume file or pasted lines). If a file is available, run `hireready bullets <file> --format json` to find the weak ones and the reasons.
2. For each weak bullet, write **two options** using the formula:
   **Action verb + what you did + how/with what + measurable result**
   > Before: "Responsible for the order API"
   > After: "Owned the order API (Python/Flask) serving [N] requests/day; cut p95 latency from [X] to [Y] ms by adding Redis caching"
3. **Numbers:** use only numbers the user gave you. Otherwise insert clear placeholders: `[N users]`, `[X%]`, `[$Y]`, `[Z hours/week]`. After the rewrites, ask **one** batched question that helps them estimate. For example: "Roughly how many users or requests? Did anything get faster, cheaper or more reliable?" Reasonable estimates are fine if the user is comfortable defending them in an interview.
4. Keep each bullet under about 30 words, past tense for past roles and present tense for the current one, with no "I"/"my".
5. Don't upgrade the user's role: "helped" can become "contributed to" or "partnered with", not "led", unless they confirm they led it.

## Good verbs by impact type

- **Built:** built, developed, engineered, launched, shipped, designed, implemented
- **Improved:** reduced, cut, increased, accelerated, optimized, streamlined, automated
- **Led:** led, owned, drove, coordinated, mentored, managed
- **Saved / earned:** saved, generated, grew, negotiated, secured
