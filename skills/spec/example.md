# Example: /spec

![Doodle of what spec does](doodle.png)

## When to reach for it
Right after your What and Why are clear, to lock down inputs, outputs, and testable acceptance criteria before writing code or automating a workflow.

## Flow
```mermaid
flowchart LR
    A["Check What + settled Why"] --> B{"Why clear?"}
    B -->|No| C["Stop: ask for settled Why"]
    B -->|Yes| D{"Small/reversible or high-stakes?"}
    D -->|Light| E["Bundle lean spec + What else?"]
    D -->|Full| F["Ask one-by-one + fresh teach-back"]
    E --> G["Wait for approval, then save spec-vN.md"]
    F --> G
```

## Input
> **What:** A plain Python script that reads `votes.csv` for our neighborhood book club and prints the winning book using ranked-choice voting.
> **Why:** Tie-breakers in group chat take three days and stall our next reading pick.
> **Stakes:** Small, private, reversible.

## Output

```markdown
# Spec: Ranked-Choice Book Poll Script
**Mode:** Light (small, private, reversible) · **Audience:** Club organizer

## Why
Tie-breakers in group chat take three days and stall our next reading pick.

## Friction Fixed
Manual vote counting and chat runoffs delay announcing the next monthly book by several days.

## Exit Criteria
- [ ] `python3 tally.py votes.csv` prints each elimination round and the winning title.
- [ ] Ties in the final round print both tied titles and exit with status 0 (never guess a winner).
- [ ] Small live test: runs cleanly on a 12-ballot sample CSV with 4 books.

## Input
UTF-8 CSV with columns `voter,choice_1,choice_2,choice_3`.

## Task
1. Validate headers and reject empty ballots with a clear line number.
2. Run instant-runoff rounds until one title exceeds 50% or remaining titles tie.
3. Print round-by-round counts and the result to stdout.

## Output
`tally.py` in the club folder; stdout summary only.

## Non-Goals
Web voting UI, email notifications, or persistent vote history.

## Constraints
Stdlib Python only; read-only on `votes.csv`; no external packages.

## Scope Cut
v0 reads a local CSV exported from the existing poll form.

## Failure Cases & Guards
- Worst case: misspelled book title splits votes (reversible).
- Guard: normalize surrounding whitespace and case, and list unique titles in round 1.
```

What else?

## It's working if
Implementers stop asking mid-build what "done" means, and small private tasks get a one-turn spec instead of a ten-page design doc.
