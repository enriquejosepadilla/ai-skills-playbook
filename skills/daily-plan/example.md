# Example: /daily-plan

![Doodle of what daily-plan does](doodle.png)

## When to reach for it
After picking your top 2 to 3 priorities for the day, to map them around fixed meetings and meals without overbooking yourself.

## Flow
```mermaid
flowchart LR
    A["Check day off, energy, and current time"] --> B{"Work day?"}
    B -->|No| C["Stop: honor day off or vacation"]
    B -->|Yes| D["Protect essentials and work-hour cap"]
    D --> E["Fit picks above waterline into open slots"]
    E --> F["Show Time | What preview + overflow"]
    F --> G["Wait for approval, then update calendar"]
```

## Input
> **Now:** 10:00 a.m., a work day, good energy.
>
> **Limits:** 4h of work, done by 6:00 p.m. **Essentials:** 1h walk, 30m lunch.
>
> **Calendar:** 11:00–12:00 supplier call.
>
> **Picks:** (1) wholesale bread quote, 1.5h; (2) pre-order form, 1.5h; *waterline*; (3) sticker redesign, 1h.

## Output

| Time | What |
| --- | --- |
| 10:00–11:00 | `NEW` Walk |
| 11:00–12:00 | Supplier call |
| 12:00–12:30 | `NEW` Lunch |
| 12:30–2:00 | `NEW` Wholesale bread quote |
| 2:00–3:30 | `NEW` Pre-order form |

**Does not fit:** sticker redesign (1h). The call, quote and form already fill the 4h limit (1 + 1.5 + 1.5).

Add these four new blocks to your calendar?

## It's working if
Your calendar reflects reality from the current hour forward, meals and movement stop getting crushed, and nothing changes on shared invites by surprise.
