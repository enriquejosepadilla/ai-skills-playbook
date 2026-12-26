# Example: /spec-execution-loop

## When to reach for it
Once a spec is approved and you want an autonomous build-verify-fix loop that only interrupts you for genuine scope or safety calls.

## Flow
```mermaid
flowchart LR
    A["Approved spec"] --> B["Fresh Builder builds strictly to contract"]
    B --> C{"DONE or QUESTION?"}
    C -->|QUESTION| D["Fresh Judge: PROCEED or NEEDS HUMAN"]
    D -->|PROCEED| B
    C -->|DONE| E["Different-model zero-context Verify"]
    E -->|PASS| F["Return receipt with Proof line"]
    E -->|FAIL| G["Retry up to 5 + spin + 1, else stop"]
    G --> B
```

## Input
> **Approved Spec:** Build `book-club/ics_export.py` that converts `meetings.csv` into an `.ics` calendar file with UTC timestamps and 30-minute reminders.
> **Exit Criteria:** (1) Valid RFC 5545 `.ics` output; (2) passes 4 unit tests including daylight-saving shift; (3) zero external packages.

## Output
- **Run 1 (Model A -> Verify on Model B):** `FAIL` — DST test failed on November fallback date.
- **Run 2 (Model B -> Verify on Model A):** `PASS` — all 3 criteria and 2 factual claims verified.

**Closing Receipt**
- **What:** Added `book-club/ics_export.py` and test suite using Python `zoneinfo`.
- **Why:** Let book club members subscribe to monthly dates with one calendar import.
- **Risks:** None (local file generator only).
- **Proof:** Verified 2026-10-14: meets contract, 3/3 PASS; claims 2/2 true. Evidence: `pytest` (4/4 passed), `ics_export.py` import inspection.
- **Models:** Builder (Model A, Model B) · Verifier (Model B, Model A).

## It's working if
Multi-step builds self-correct failed verifications without pinging you, and never claim success until a different model proves every criterion.
