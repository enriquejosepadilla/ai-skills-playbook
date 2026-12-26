# Example: /retro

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
> Run `/retro` on our neighborhood bakery's **Fall Street Fair Booth** project (goal: sell 200 pastry boxes and collect 50 newsletter signups; actual: sold 200 boxes by 1 p.m., collected 18 signups).

## Output
```markdown
# Retro: Fall Street Fair Booth
- **Date:** 2026-10-18
- **Facts:** Goal was 200 pastry boxes + 50 newsletter signups. Actual: 200 boxes sold by 1 p.m.; 18 signups recorded.

## 1. What was supposed to happen?
"Confirmed — 200 boxes and 50 newsletter signups."

## 2. What actually happened?
"We sold out two hours early, which felt great, but the line moved so fast nobody had time to type their email on our tablet."

## 3. Why was there a difference?
"The tablet sat behind the register instead of on a side stand, and I was too busy bagging boxes to mention it."

## 4. What to keep?
"Pre-boxing mixed assortments of four — cut checkout time in half."

## One Change
- **Tag:** better chances
- **Change:** Put a printed QR signup sign on a separate table beside the pickup area so customers can scan while waiting.
```

## It's working if
Every finished project leaves behind one concrete, acted-on improvement instead of a ten-bullet postmortem nobody ever reads again.
