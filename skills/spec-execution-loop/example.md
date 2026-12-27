# Example: /spec-execution-loop

![Doodle of what spec-execution-loop does](doodle.png)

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
> **Approved spec:** `export.py` turns `meetings.csv` into a calendar file, `meetings.ics`.
>
> **Why:** Members can add every book club meeting to their calendar in one import.
>
> **Exit Criteria:** (1) each row becomes one event; (2) start times stay right when the clocks change.
>
> **Models:** A and B.
>
> **What the sessions send back (2026-10-14):**
> - **Try 1:** A builds. B's `/verify` returns `FAIL` on criterion 2: the November meeting is one hour late.
> - **Try 2:** B builds from that fail table and claims "both tests pass". A's `/verify` runs `test_export.py` and returns `PASS` on both criteria and the claim.

## Output
**Closing receipt**
- **What:** `export.py` turns `meetings.csv` into `meetings.ics`. It passed on try 2; on try 1 the November meeting was one hour late.
- **Why:** Members can add every book club meeting to their calendar in one import.
- **Risks:** none raised.
- **Proof:** Verified 2026-10-14: meets contract, 2/2 PASS; claims 1/1 true. Evidence: `test_export.py`
- **Models:** try 1 built by A, verified by B; try 2 built by B, verified by A.

## It's working if
Multi-step builds self-correct failed verifications without pinging you, and never claim success until a different model proves every criterion.
