# Example: /teach

![Doodle of what teach does](doodle.png)

## When to reach for it
When you have a saved `roadmap.md` and want an active, bite-sized Socratic lesson instead of a wall of textbook lecture text.

## Flow
```mermaid
flowchart LR
    A["Open roadmap and cited passages"] --> B["Recall 1 prior miss + check gaps"]
    B --> C["Short Socratic turns (<=150 words, 1 question)"]
    C --> D["Ask 'What did you learn?' + 3-question quiz"]
    D --> E["Fresh session fact-checks teaching messages"]
    E --> F["Update roadmap with verbatim takeaway"]
```

## Input
> Run Lesson 1 (`Starter Ecology`) from `sourdough/roadmap.md`. Learner replies they know yeast makes bread rise, not what bacteria do.

## Output

**Turn 1 (teaching turn — 77 words via `wc -w`, 1 question):**
```text
Wild yeast           -> eats sugar -> CO2 gas (rise)
Lactic acid bacteria -> eat sugar  -> lactic acid (flavor + preservation)
```
In a sourdough starter, both live in the same jar. Warm water speeds up both, while cooler temperatures slow yeast faster than some acid-producing bacteria.

If you leave a mixed dough in a cold fridge overnight instead of a warm counter, how would you expect the flavor and rise speed to shift, and why?

*(After learner explains, completes 3-question quiz, and gives their takeaway -> fresh session verifies 5/5 factual claims against the cited guide -> updates `roadmap.md` with Lesson 1 marked `Done`.)*

## It's working if
You do most of the thinking during the lesson, every message fits on one phone screen without scrolling, and zero hallucinated facts slip into your notes.
