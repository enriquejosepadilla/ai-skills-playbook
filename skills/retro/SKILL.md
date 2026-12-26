---
name: "retro"
description: "Use when finishing a project or milestone to run a brief after-action reflection and capture at most one concrete improvement. Not for daily or weekly recaps, multi-model panels, or mid-project critiques."
metadata:
  version: "1.0.0"
---

# /retro: finished project -> after-action notes + at most one change

## Goal
Run a fast, honest [after-action review](https://en.wikipedia.org/wiki/After-action_review) on a finished project so you capture at most one real improvement without retyping facts already recorded.

## Input
A project link, folder, or task summary (plus an optional personal list of recurring pitfalls to hold up as a mirror). Missing the project? Ask which finished project to review and stop.

## Steps
1. **Gather linked facts.** Read the project's Why, acceptance criteria, closing summary, dates, shipped artifacts, and any leftover tasks. Show only verified facts with links — no grades or commentary.
2. **Walk the four after-action questions one at a time.** Wait for the answer to each before asking the next:
   1. **What was supposed to happen?** Pre-fill by quoting the recorded Why and acceptance criteria; ask the owner to confirm or adjust.
   2. **What actually happened?** Pre-fill from the closing summary and shipped deliverables; ask what is missing, including how it felt (energy, stress, surprises).
   3. **Why was there a difference?** If it went as planned or better, ask: *What made it work, and what hidden cost or friction did it carry?* If a personal pitfalls list exists, display it as a neutral mirror without diagnosing.
   4. **What should we keep?**
3. **Capture at most one change.** Ask for zero or one concrete change to carry forward. Tag it either **better chances** (upside habit) or **guardrail** (prevents repeat failure). If one is chosen, record it as one draft follow-up task.
4. **Save the retro file.** Write `<retro-dir>/<slug>/<slug>-retro.md` with the project link, date, gathered facts, the four questions with verbatim answers, and the single tagged change (or `None`).

## Output
One concise Markdown retro file containing:
- Project link and date
- Linked facts summary
- All four questions with verbatim human answers (plus confirmed pre-fills)
- At most one tagged change (`better chances` or `guardrail`) with its follow-up link, or `None`

## Constraints
- **Verbatim answers only:** record the owner's words exactly; never paraphrase or answer on their behalf.
- **Facts only from the agent:** never grade performance or editorialize.
- **Mirror, not verdict:** show any recurring-pitfalls list at question 3 without claiming one caused the outcome.
- **One-change cap:** file zero or one improvement; never spawn a laundry list of action items.
