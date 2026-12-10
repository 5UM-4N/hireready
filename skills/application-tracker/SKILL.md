---
name: application-tracker
description: Track the user's job applications locally (add, update status, list, stats, follow-ups due) and draft follow-up emails. Use when the user says they applied somewhere, got a reply or interview, wants to see their applications, or asks who to follow up with.
---

# Application tracker

Uses the `hireready track` commands, which store data in `~/.hireready/applications.csv`. The CSV opens in Excel or Google Sheets.

## Commands

```bash
hireready track add "Company" "Role" --url <posting-url> --score <match-score> --notes "referral from Sam"
hireready track list                       # all applications
hireready track list --status interview    # filter
hireready track update <id> --status interview --note "Tech screen Tue 2pm"
hireready track due --days 7               # active applications with no update for 7+ days
hireready track stats                      # response rate and interview rate
hireready track rm <id>
```

Statuses: saved, applied, screening, interview, offer, rejected, ghosted, withdrawn.

## Behaviour

- When the user mentions applying, hearing back, or an interview, offer to log it, and run the command once they agree.
- If they ran `job-match` for that job in this conversation, pass the score with `--score`.
- For `due` results, offer to **draft a short follow-up email** for each: 3–4 sentences, polite, referencing the role and date applied, restating one relevant strength, and asking about next steps. Show the draft; never send anything yourself.
- Weekly check-in, if the user asks: run `stats` and `due`, then summarise in two lines and suggest one improvement. For example, a low response rate is usually a resume/targeting issue, so suggest `job-match` and `tailor-resume`.

## Privacy

Everything stays on the user's machine. Don't paste the CSV contents anywhere outside this conversation.
