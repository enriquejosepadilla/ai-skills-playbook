# Example: /lesson-plan

## When to reach for it
When you want to learn a new skill or domain systematically and avoid wandering across random tutorials with unverified links.

## Flow
```mermaid
flowchart LR
    A["Ask <=3 prior-knowledge questions"] --> B["Show visual roadmap with outcomes"]
    B --> C{"Learner approves?"}
    C -->|No| D["Revise roadmap and stop"]
    C -->|Yes| E["Find 3-10 diverse public sources"]
    E --> F["Open each source; swap broken links"]
    F --> G["Save roadmap.md"]
```

## Input
> "Help me build a 2-lesson plan to learn sourdough starter basics from scratch. I have baked yeast bread before, never kept a starter."

## Output
```markdown
# Roadmap: Sourdough Starter Basics

## Goal
Maintain a healthy sourdough starter and explain how wild yeast and lactic acid bacteria shape rise and flavor.

## Known
- **Known:** Basic commercial-yeast mixing and oven baking.
- **Untested:** Wild-yeast feeding cycles, lactic acid bacteria balance, temperature effects.

## Lessons
1. **Now — Starter Ecology:** wild yeast vs. lactic acid bacteria. *After this you can:* explain what each microbe produces and why temperature shifts sourness.
2. **Next — Feeding & Peak Timing:** flour ratios and fermentation cues. *After this you can:* feed a starter on schedule and tell when it is peak-active.

## Sources
- [Wikipedia: Sourdough](https://en.wikipedia.org/wiki/Sourdough) (opened, readable)
- [Wikipedia: Fermentation in food processing](https://en.wikipedia.org/wiki/Fermentation_in_food_processing) (opened, readable)
- [Wikipedia: Lactic acid bacteria](https://en.wikipedia.org/wiki/Lactic_acid_bacteria) (opened, readable)

## Progress
*(Populated after each lesson.)*
```

## It's working if
Every learning sprint starts with clear "after this you can..." outcomes, skips what you already know, and never breaks mid-lesson on a dead or paywalled link.
