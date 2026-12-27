# Example: /change-delivery-pipeline

![Doodle of what change-delivery-pipeline does](doodle.png)

## When to reach for it
When you are changing an important skill, automation, or shared rule and want rigorous spec checks, cross-model code review, and double verification without babysitting every step.

## Flow
```mermaid
flowchart LR
    A["Ideate Why + check prior art"] --> B["Multi-model Spec + Upgrade + Kiss-it + Claims verify"]
    B --> C["Owner approves spec once"]
    C --> D["Model A builds; Model B reviews commit"]
    D --> E["Double zero-context Verify (A and B)"]
    E -->|Both PASS| F["Deliver verified PR receipt"]
    E -->|FAIL| G["Simplify & retry up to 5 + spin + 1, else stop"]
    G --> D
```

## Input
> "Create a new automation that validates our bakery's supplier price CSV every Monday and flags any ingredient jumping more than 10%." Type: `automation`.

## Output
- **Step 2:** Confirmed Why ("Catch silent flour/butter price hikes before weekly baking margins disappear"). Prior art: plain Python script beats third-party ERP SaaS.
- **Step 3:** Approved `spec-v1.md` (Light mode, upgrade accepted to check prices with a local script before any AI runs, 2 scope cuts applied, claims verified `PASS`).
- **Step 4:** Model A implemented `check_prices.py` + unit tests; Model B reviewed commit `a1b2c3d` (0 merge blockers; 1 edge case logged for renamed SKUs).
- **Step 5:** Double zero-context `/verify` on Model A and Model B -> both `PASS` (4/4 criteria, 3/3 claims).
- **Elapsed time:** 18 min · **Judge exits:** none needed · **Deliverable:** PR `#14` ready to merge.

## It's working if
Complex changes go from vague idea to double-verified PR in one approval pause instead of six messy back-and-forth fix cycles.
