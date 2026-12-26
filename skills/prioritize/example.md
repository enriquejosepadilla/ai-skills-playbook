# Example: /prioritize

## When to reach for it
At the start of a busy day or week when five good projects compete for your attention and you need an honest rank order before time-blocking.

## Flow
```mermaid
flowchart LR
    A["Check day off and energy"] --> B{"Normal capacity?"}
    B -->|Low or off| C["Stop: suggest rest or 1 light pick"]
    B -->|Yes| D["Trace candidates to intrinsic why"]
    D --> E["Rank top 4 + stress-test close call"]
    E --> F["List up to 3 unblocked tasks per pick"]
    F --> G["Return table + dependency diagram + waterline prompt"]
```

## Input
> "What should I work on today for our neighborhood bakery? Energy is high. Candidates: (1) finalize Friday wholesale bread quote for two cafes (deadline tonight); (2) redesign our pastry box sticker; (3) fix the broken online pre-order form; (4) research espresso machines for next year."

## Output

| Rank | Project | Why it matters | Next unblocked actions |
| --- | --- | --- | --- |
| 1 | Fix broken online pre-order form | Unblocks weekend orders already coming in from regulars | Reproduce checkout error; fix tax calculation; run test order |
| 2 | Finalize Friday wholesale quote | Protects recurring weekly revenue before tonight's cutoff | Confirm flour cost per loaf; draft 2-tier price sheet; prepare email preview |
| 3 | Redesign pastry box sticker | Improves brand recall at weekend markets (no hard deadline) | Pick 2 font options; review printer proof |
| 4 | Research espresso machines | Exploratory for next year; changes nothing today | `SPEC FIRST`: define budget and counter space |

**Close-call lens ([Cost of delay](https://en.wikipedia.org/wiki/Cost_of_delay)):** Fixing the pre-order form beats the wholesale quote because every hour the form stays broken loses live weekend orders, while the quote only needs to go out before evening.

```mermaid
flowchart LR
    P1["Fix checkout tax bug"] --> G1["Weekend pre-orders flow"]
    P2["Draft 2-tier price sheet"] --> G2["Send wholesale quote before tonight"]
    P3["Pick 2 sticker fonts"] --> G3["Approve printer proof"]
    P4["SPEC FIRST: espresso budget"] --> G4["Next-year equipment decision"]
```

Which picks are you taking today, and where is your waterline (default: top 2)?

## It's working if
Urgent-looking busywork drops below the waterline, and you start every day knowing both what matters most and what is explicitly okay to skip.
