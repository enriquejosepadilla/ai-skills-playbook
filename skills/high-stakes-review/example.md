# Example: /high-stakes-review

## When to reach for it
Before sending a pitch memo, grant proposal, partnership email, or legal summary where one exaggerated number or sloppy promise would cost credibility.

## Flow
```mermaid
flowchart LR
    A["Copy draft + pick reader lens"] --> B["Kiss-it: simplify and strip hype/jargon"]
    B --> C["Independent Review through reader lens"]
    C --> D["Fresh zero-context Verify on every claim"]
    D --> E{"0 FAIL and 0 UNVERIFIED?"}
    E -->|No| F["Source, label estimate, or cut; re-verify up to cap"]
    F --> D
    E -->|Yes| G["Stop at PASS preview + Claims Ledger"]
```

## Input
> **Lens:** `investor` (local small-business loan officer)
> **Draft excerpt:** "Maple Street Bakery doubled revenue every quarter this year with zero customer churn and our new espresso bar will add $120k next year."
> **Primary source:** `accounting/2026-quarterly.csv` (Q1 $42,000; Q2 $58,000; Q3 $64,000).

## Output
**Status:** `PASS` (after 1 revision pass) · **Elapsed:** 6 min

**Verified Preview:**
> "Maple Street Bakery grew quarterly revenue 52% from Q1 ($42,000) to Q3 ($64,000) in 2026, with Q2 at $58,000. We plan to add an espresso counter and will share a separate costed forecast once equipment quotes are finalized."

**Claims Ledger**

| # | Claim | Mark | Evidence |
| --- | --- | --- | --- |
| 1 | Q1 2026 revenue was $42,000 | PASS | `accounting/2026-quarterly.csv` row 1 |
| 2 | Q2 2026 revenue was $58,000 | PASS | `accounting/2026-quarterly.csv` row 2 |
| 3 | Q3 2026 revenue was $64,000 | PASS | `accounting/2026-quarterly.csv` row 3 |
| 4 | Q1 to Q3 growth was 52% | PASS | Computed from rows 1 and 3 (`(64,000 - 42,000) / 42,000 = 52.4%`) |

*(Unbacked claims — "doubled every quarter", "zero customer churn", and "$120k next year" — were cut instead of guessed.)*

## It's working if
External memos read plainly, survive hard follow-up questions, and never embarrass you with an accidental exaggeration.
