# Example: /can-we-do-this-better

## When to reach for it
Right after drafting a spec and before approving it, to catch architectural shortcuts that save huge upkeep or token cost.

## Flow
```mermaid
flowchart LR
    A["Read draft spec and Why"] --> B["Test 10 leverage patterns silently"]
    B --> C["Filter through Step-Change Bar"]
    C --> D{"Any qualify?"}
    D -->|No| E["Return: None — build the draft as written"]
    D -->|Yes| F["Merge, rank, and return 1-3 upgrades"]
```

## Input
> **Draft spec — Bakery Low-Flour Alert**
> Why: Never run out of bread flour before Friday baking.
> Plan: Every hour, wake an LLM agent to read `inventory.csv`, decide whether flour is under 20 kg, and draft a supplier order email. Maintain a second file `thresholds.md` summarizing the alert rules for staff.

## Output

| Pattern | Upgrade | Why it is a step-change | Cost |
| --- | --- | --- | --- |
| 6. Local script pre-check > AI wake | Run a 10-line local Python threshold check on cron and invoke the model only when flour drops below 20 kg. | Eliminates ~95% of hourly AI calls and avoids false alarms from model drift. | 10 lines of stdlib Python |
| 5. Generate > sync | Store thresholds in one JSON config and render `thresholds.md` from it instead of editing two files. | Deletes config-vs-doc drift permanently. | 15 lines in the same script |

## It's working if
Most checks return either `None — build the draft as written` or one crisp structural swap that deletes an entire class of recurring toil.
