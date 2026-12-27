# Example: /break-it-down

![Doodle of what break-it-down does](doodle.png)

## When to reach for it
After a long code review, spec check, or event checklist leaves 4 to 10 open questions and you want to settle them cleanly without decision fatigue.

## Flow
```mermaid
flowchart LR
    A["Group decisions; auto-apply settled hows"] --> B["Ask 1 question (k/N) with 2-4 options, rec first"]
    B --> C["Stop and wait for owner reply"]
    C --> D["Record answer and apply reversible action"]
    D --> E{"More decisions left?"}
    E -->|Yes| B
    E -->|No| F["Post one-line summary of all choices"]
```

## Input
> Open decisions from our hiking club's spring website refresh:
> 1. Should dates use `YYYY-MM-DD`? *(already required by repo style rule)*
> 2. Publish trail difficulty as Easy/Moderate/Hard or numeric 1–5?
> 3. Show exact carpool meetup street addresses publicly or only to logged-in members?
> 4. Archive last year's hikes under `/archive` or keep all hikes on one page?

## Output

*(Auto-applied settled rule: kept ISO `YYYY-MM-DD` dates per repo style.)*

**Topic: Trail listings (1/3)**
How should trail difficulty appear on public hike cards?
1. **Easy / Moderate / Hard (Recommended)** — immediately clear to new hikers without a legend.
2. **Numeric 1–5 scale** — finer steps, but requires an explanation key on every page.

*(Waits for answer -> updates cards -> then asks 2/3 -> acts -> asks 3/3 -> acts -> closes:)*

**Settled:** ISO dates kept (rule); Easy/Moderate/Hard labels applied; carpool addresses restricted to member view; past hikes moved to `/archive`.

## It's working if
A scary pile of 8 open questions gets cleared in quick low-friction replies, and every answer actually takes effect before the next question lands.
