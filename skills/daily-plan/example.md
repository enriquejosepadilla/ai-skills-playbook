# Example: /daily-plan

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
> Current time: 10:00 AM. Defaults: max 5h work (project blocks + work meetings), cutoff 6:00 PM, 30m lunch, 1h walk.
> Existing calendar: 11:00–12:00 Supplier call (shared), 3:30–4:30 Oven technician visit.
> Confirmed picks (waterline = 2): (1) Fix bakery pre-order form (1.5h), (2) Wholesale bread quote (1.5h), (3) Sticker redesign (1h — below waterline).

## Output

**Heads-up:** Work total is 5.0h (at the 5h cap: 1.5h pre-order form + 1h supplier call + 1.5h wholesale quote + 1h oven technician). Lunch and walk stay protected.

| Time | What |
| --- | --- |
| 10:00–11:00 | `NEW` Fix bakery pre-order form (part 1) |
| 11:00–12:00 | Supplier call |
| 12:00–12:30 | `NEW` Lunch |
| 12:30–1:00 | `NEW` Fix bakery pre-order form (part 2) |
| 1:00–2:30 | `NEW` Wholesale bread quote |
| 2:30–3:30 | `NEW` Afternoon walk |
| 3:30–4:30 | Oven technician visit |

**Does not fit (below waterline / at 5h cap):** Sticker redesign.
Approve these calendar blocks?

## It's working if
Your calendar reflects reality from the current hour forward, meals and movement stop getting crushed, and nothing changes on shared invites by surprise.
