# Example: /summarize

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
> Pasted 1,400-word article explaining how one small bakery cut leftover waste in half while keeping daily revenue steady by trimming Tuesday loaves from eleven varieties down to four core bestsellers. Active project: Maple Street Bakery weekday baking schedule.

## Output

**What** Cutting weekday variety to a few core loaves can reduce unsold bakery waste while keeping daily revenue steady.
**Why** Fewer dough batches simplify forecasting and keep shelves stocked with bestsellers instead of slow-moving specialty items.
**Example** One corner bakery trimmed Tuesday offerings from eleven loaves to four and cut leftover waste by half.

```text
11 weekday loaves -> hard forecast -> high waste
 4 core loaves    -> clear demand  -> half waste
```

**For you (added)** Pilot a four-loaf Tuesday menu at Maple Street Bakery for two weeks.
**Grain of salt** Based on one shop's self-reported trial.

*(98 words total via `wc -w`, including labels and visual)*

## It's working if
Every summary fits on one screen without scrolling, never exaggerates what the source proved, and ends with one actionable idea.
