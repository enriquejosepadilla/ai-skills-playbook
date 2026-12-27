# Example: /personal-glossary

![Doodle of what personal-glossary does](doodle.png)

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
> **File:** `glossary.md` (no "Trail tax" entry yet) · **Today:** 2026-10-14
>
> Add to my glossary: "Trail tax: the packing, driving and cleanup time that makes a 40-minute hike take two hours."

## Output

```markdown
## Trail tax
- **My definition:** The packing, driving and cleanup time that makes a 40-minute hike take two hours.
- **Source:** [Wikipedia: Overhead (business)](https://en.wikipedia.org/wiki/Overhead_(business))
- **Overlap:** Partial. The article is about the ongoing costs of running a business that can't easily be tied to one product; trail tax is time, not money, and it belongs to one hike.
- **Added:** 2026-10-14
```

Saved "Trail tax" to `glossary.md`: partial overlap with overhead, the closest idea I found.

## It's working if
Your personal glossary grows cleanly over months without duplicating well-known textbook concepts under new names, and genuinely fresh ideas stand out as essay seeds.
