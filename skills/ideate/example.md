# Example: /ideate

![Doodle of what ideate does](doodle.png)

## When to reach for it
When an exciting idea shows up and you want to verify why it matters before jumping into tools, designs, or building.

## Flow
```mermaid
flowchart LR
    A["Check open tasks and priorities"] --> B{"Serves top priorities?"}
    B -->|No| C["Pause: continue or park draft?"]
    B -->|Yes| D["Ask 1-2 open why questions"]
    C -->|Park| E["Stop: keep as parked draft"]
    C -->|Continue| D
    D --> F["Draft inversion and confirm verbatim why"]
    F --> G["Emit Why Summary"]
```

## Input
> "I want to build a loyalty stamp app for our neighborhood bakery."
> Active top priority: "Cut weekend checkout line wait times under 3 minutes."
> User confirms: "Continue anyway — I want to explore why."
> Q1 ("What changes for the bakery if this works?"): "Regulars come back on slow Tuesday mornings."
> Q2 ("Why Tuesdays specifically?"): "We throw away 30% of our Tuesday croissants."
> Confirmed why sentence: "We throw away 30% of our Tuesday croissants and want regulars back on slow Tuesday mornings."

## Output
```markdown
## Why Summary
- **What:** Encourage bakery regulars to visit on Tuesday mornings.
- **Why:** We throw away 30% of our Tuesday croissants and want regulars back on slow Tuesday mornings.
- **Why Chain:**
  1. What changes if this works? -> Regulars visit on slow Tuesday mornings.
  2. Why Tuesdays specifically? -> 30% of Tuesday croissants go unsold and get thrown away.
- **Stakes:** small/private/reversible
- **Inversion (why-risk):** We would regret building a loyalty program if Tuesday waste is caused by baking too much rather than low foot traffic — change mind if a 2-week batch reduction solves waste faster.
- **Parked Whys:** None
```

## It's working if
Vague "build X" ideas turn into sharp one-sentence problems before any code or spec is written, and shiny distractions get parked early.
