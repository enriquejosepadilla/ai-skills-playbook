# Example: /can-we-do-this-better

![Doodle of what can-we-do-this-better does](doodle.png)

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
> **Draft spec: low-flour alert for our bakery**
>
> **Why:** Never run out of bread flour before Friday baking.
>
> **Plan:** Every hour, wake an AI agent to read `inventory.csv`, check whether flour is under 20 kg, and if so draft an order email for the owner to send. Keep the 20 kg limit in the agent's prompt, and copy it by hand into `rules.md` for staff.
>
> **Exit criteria:** a draft order is ready within an hour of flour dropping under 20 kg.
>
> **Constraint:** the owner sends every order.
>
> **Tools:** Python and a scheduler.

## Output

| Pattern | Upgrade | Why it is a step-change | Cost |
| --- | --- | --- | --- |
| 6. Local script pre-check > AI wake | Each hour, a small Python script checks the flour. It wakes the agent only when flour is under 20 kg. | No AI call in any hour when there is enough flour. | One small script |
| 5. Generate > sync | Keep the 20 kg limit in one settings file. The script reads it and writes `rules.md` from it. | The staff copy can't fall out of step with the real limit. | One settings file and a few more lines in that script |

## It's working if
Most checks return either `None — build the draft as written` or one crisp structural swap that deletes an entire class of recurring toil.
