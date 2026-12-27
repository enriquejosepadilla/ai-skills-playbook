# Example: /lesson-plan

![Doodle of what lesson-plan does](doodle.png)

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
> "Teach me to keep a sourdough starter alive and explain how it works. Save the plan in `sourdough/roadmap.md`."
>
> **Answers to the quick questions:** "I've baked bread with store-bought yeast. I've never kept a starter."
>
> **After seeing the two-lesson roadmap:** "Yes, go ahead."

## Output
Saved to `sourdough/roadmap.md`:

```markdown
# Roadmap: Sourdough Starter

## Goal
Keep a sourdough starter alive and explain how it works.

## Known
- **Known (skipped):** baking bread with store-bought yeast.
- **Untested:** what lives in a starter, and how to feed one.

## Lessons
1. **Now: what lives in a starter.** Yeast makes bread rise, and bacteria make it sour. *After this you can* explain what each one does.
2. **Next: feeding a starter.** Regular flour and water keep it alive. *After this you can* feed a starter and tell when it's ready to bake with.

## Sources
All three opened and readable.
- Video with captions: [The beneficial bacteria that make delicious food](https://www.youtube.com/watch?v=eksagPy5tmQ) (lesson 1)
- Paper: [The diversity and function of sourdough starter microbiomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC7837699/) (lesson 1)
- Article: [Sourdough Starters](https://extension.sdstate.edu/sourdough-starters) (lesson 2)

## Progress
(empty until the first lesson)
```

## It's working if
Every learning sprint starts with clear "after this you can..." outcomes, skips what you already know, and never breaks mid-lesson on a dead or paywalled link.
