# Example: /summarize

![Doodle of what summarize does](doodle.png)

## When to reach for it
When you have a long article, talk transcript, or meeting notes and want the core idea, proof, and one concrete takeaway in 20 seconds on a phone screen.

## Flow
```mermaid
flowchart LR
    A["Check text present; disclose partial coverage"] --> B["Extract What, Why, Example grounded in text"]
    B --> C["Draw 1 phone-narrow plain-text visual"]
    C --> D["Add project fit + evidence-only caveat"]
    D --> E["Count all words; trim strictly under 100"]
    E --> F["Re-check hedges after trimming"]
```

## Input
> **Project:** Maple Street Bakery's weekday baking schedule.
>
> **Pasted:** a full 1,400-word article by the owner of a corner bakery. It says:
> - They used to bake eleven kinds of bread every Tuesday. Guessing how many of each would sell was hard, so a lot went to waste.
> - They cut Tuesdays to their four best sellers. Tuesday waste fell by half, and Tuesday sales held steady.
> - "Baking fewer kinds can cut waste without losing sales. We've only tried it in our own shop."

## Output

**What** Baking fewer kinds of bread can cut waste without losing sales.

**Why** With fewer kinds, there is less guessing about how many of each will sell.

**Example** One bakery cut Tuesdays from eleven kinds to its four best sellers; waste fell by half and sales held steady.

```text
Tuesday | Kinds | Waste
Before  | 11    | usual
After   | 4     | half
```

**For you (added)** Try only your four best sellers one Tuesday at Maple Street Bakery.

**Grain of salt** Tried in only one shop.

## It's working if
Every summary fits on one screen without scrolling, never exaggerates what the source proved, and ends with one actionable idea.
