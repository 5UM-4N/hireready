# Changelog

## 0.1.0 — unreleased

First release.

* `hireready scan`, `match`, `ats`, `bullets` and `skills` commands. Text, JSON and Markdown output.
* Reads .txt, .md, .docx (no dependencies) and .pdf (`[pdf]` extra). Detects tables, text boxes, multi-column layouts, images, header-only contact details and Word bullet lists in .docx.
* Skill lexicon with ~190 skills and aliases, with careful handling of ambiguous words (Go, R, C, Swift, Spring…).
* Job-description parsing: required vs preferred skills, years of experience, degree, title.
* Experience estimation from date ranges, merging overlapping roles.
* Local application tracker (`hireready track`), stored as CSV.
* Claude Code plugin with 7 skills: job-match, tailor-resume, ats-check, bullet-rewriter, cover-letter, interview-prep, application-tracker.
