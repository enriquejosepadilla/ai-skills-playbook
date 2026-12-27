# Example: /retro

![Doodle of what retro does](doodle.png)

## When to reach for it
Right after closing a multi-day project or event, while lessons are fresh and before moving on to the next thing.

## Flow
```mermaid
flowchart LR
    A["Gather linked facts from finished project"] --> B["Walk 4 AAR questions one by one"]
    B --> C["Show optional pitfalls list as mirror at Q3"]
    C --> D["Ask for zero or one tagged change"]
    D --> E["Save retro file with verbatim answers"]
```

## Input
> `/retro https://example.org/projects/fair-booth` · **Save in:** `retros/` · **Today:** 2026-10-18
>
> **On the project page:** Why: "Meet new customers." Done when: "Sell 200 pastry boxes and collect 50 newsletter signups." Closing summary: "Sold 200 boxes. Collected 18 signups."
>
> **The owner's answers, one at a time:**
> 1. "Yes, that was the plan."
> 2. "We sold out early, which felt great, but hardly anyone stopped to sign up."
> 3. "The signup sheet was behind the register, so nobody saw it."
> 4. "Packing the boxes the night before."
>
> **One change:** "Put the signup sheet on the pickup table." The owner tags it a guardrail. Draft task: `https://example.org/tasks/signup-sheet`

## Output
Saved to `retros/fair-booth/fair-booth-retro.md`:

```markdown
# Retro: Fair Booth
- **Project:** https://example.org/projects/fair-booth
- **Date:** 2026-10-18
- **Facts** ([project page](https://example.org/projects/fair-booth)): sold 200 of 200 pastry boxes; collected 18 of 50 newsletter signups.

## 1. What was supposed to happen?
Recorded: "Meet new customers." "Sell 200 pastry boxes and collect 50 newsletter signups."
Answer: "Yes, that was the plan."

## 2. What actually happened?
Recorded: "Sold 200 boxes. Collected 18 signups."
Answer: "We sold out early, which felt great, but hardly anyone stopped to sign up."

## 3. Why was there a difference?
Answer: "The signup sheet was behind the register, so nobody saw it."

## 4. What should we keep?
Answer: "Packing the boxes the night before."

## One change
- **Tag:** guardrail
- **Change:** "Put the signup sheet on the pickup table."
- **Follow-up:** https://example.org/tasks/signup-sheet
```

## It's working if
Every finished project leaves behind one concrete, acted-on improvement instead of a ten-bullet postmortem nobody ever reads again.
