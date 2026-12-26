# Example: /personal-glossary

## When to reach for it
Whenever you coin or crystallize a mental model in your own words and want to check whether it already has a name in the wider world before saving it.

## Flow
```mermaid
flowchart LR
    A["Headline user's definition in 1 sentence"] --> B["Search and read actual Wikipedia article"]
    B --> C{"Matching concept found?"}
    C -->|Yes| D["Link concept page + state exact overlap"]
    C -->|No| E["Search 2+ angles; mark frontier + Nearby"]
    D --> F["Check duplicates; insert alphabetically"]
    E --> F
```

## Input
> Add to my glossary: "Trail tax — the hidden setup and teardown minutes around a short hike that make a 40-minute loop actually eat two hours of your morning."

## Output

Saved to `glossary.md` (partial overlap with an existing business-accounting concept):

```markdown
## Trail tax
- **My definition:** The hidden setup and teardown minutes around a short hike that make a 40-minute loop actually eat two hours of your morning.
- **Source:** [Wikipedia: Overhead (business)](https://en.wikipedia.org/wiki/Overhead_(business))
- **Overlap:** Partly covered — "overhead" captures fixed preparation costs in general; "trail tax" applies the idea specifically to short outdoor outings.
- **Added:** 2026-10-14
```

## It's working if
Your personal glossary grows cleanly over months without duplicating well-known textbook concepts under new names, and genuinely fresh ideas stand out as essay seeds.
