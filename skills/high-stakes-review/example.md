# Example: /high-stakes-review

![Doodle of what high-stakes-review does](doodle.png)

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
> **Lens:** `custom` (a bank loan officer)
>
> **Purpose:** support a loan request by showing how revenue is growing.
>
> **Draft:** "Maple Street Bakery doubled revenue every quarter this year with zero customer churn."
>
> **Source:** `revenue-2026.csv`: Q1 $42,000 (row 1), Q2 $58,000 (row 2), Q3 $64,000 (row 3).
>
> **Clock:** 2026-10-14, started 10:00, finished 10:06.

## Output
**Status:** `PASS` · **Elapsed:** 6 min

**Final preview (not sent):**
> "Maple Street Bakery's quarterly revenue grew 52% in 2026, from $42,000 in Q1 to $64,000 in Q3."

**Claims Ledger**

| # | Claim | Mark | Evidence |
| --- | --- | --- | --- |
| 1 | Q1 2026 revenue was $42,000 | PASS | `revenue-2026.csv` row 1 |
| 2 | Q3 2026 revenue was $64,000 | PASS | `revenue-2026.csv` row 3 |
| 3 | That is 52% growth | PASS | (64,000 - 42,000) / 42,000 = 52.4% |

**Cut from the draft:** "doubled revenue every quarter" (the file shows otherwise) and "zero customer churn" (no source).

**Verifier's reply, unchanged:**

```markdown
| # | Criterion, then claim (quoted) | Mark | Evidence |
| --- | --- | --- | --- |
| 1 | "$42,000 in Q1" | PASS | `revenue-2026.csv` row 1 |
| 2 | "$64,000 in Q3" | PASS | `revenue-2026.csv` row 3 |
| 3 | "grew 52% in 2026" | PASS | (64,000 - 42,000) / 42,000 = 52.4% |
Not graded: none
VERDICT: PASS
Proof: Verified 2026-10-14: claims 3/3 true. Evidence: `revenue-2026.csv`
```

## It's working if
External memos read plainly, survive hard follow-up questions, and never embarrass you with an accidental exaggeration.
