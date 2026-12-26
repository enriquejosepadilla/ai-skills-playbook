# Skill template

Copy the first block to `skills/<name>/SKILL.md` and the second block to `skills/<name>/example.md`. Fill in every part and remove every HTML comment.

Reference example: [verify](skills/verify/SKILL.md) and [its example](skills/verify/example.md).

## `SKILL.md`

````markdown
---
name: "<name>"
description: "Use when <concrete trigger or symptom>. Not for <closest adjacent request that must not trigger it>."
metadata:
  version: "1.0.0"
---

# /<name>: <what goes in> -> <what comes out>

## Goal
<!-- One job, one sentence. -->

## Input
<!-- Required inputs, any required companion skills or second model, and exact stop behavior when inputs are missing. -->

## Steps
1. <concrete, verifiable step>

## Output
<!-- Exact artifact or reply shape, required fields, and where it lands. -->

## Constraints
<!-- Stop rules, hard safety boundaries, and what the skill never does. -->
````

## `example.md`

````markdown
# Example: /<name>

## When to reach for it
<!-- One line describing the moment to invoke this skill. -->

## Flow
```mermaid
flowchart LR
    A["Step 1"] --> B{"Check?"}
    B -->|Yes| C["Produce output"]
    B -->|No| D["Stop cleanly"]
```

## Input
<!-- Short made-up input (for example: a bakery, book club, or hiking trip). -->

## Output
<!-- Exact structured output the skill returns. -->

## It's working if
<!-- One or two lines describing what you notice when this skill helps. -->
````

## Ship checklist

- [ ] `SKILL.md` is 500 words or fewer (`wc -w`), has all six parts in order (header + Goal, Input, Steps, Output, Constraints), zero HTML comments, and zero regular expressions.
- [ ] `name` uses only lowercase letters, numbers, and hyphens, and matches the folder name `skills/<name>/`.
- [ ] `description` starts with `"Use when "` and includes `"Not for "`, stating only triggers and non-triggers (never summarizing the steps).
- [ ] Standalone by default: names no other skill unless it is an explicit multi-skill workflow or two-skill composition (and lists required skills/models up front in `Input`).
- [ ] `example.md` has all five parts in order (`When to reach for it`, `Flow`, `Input`, `Output`, `It's working if`), with a 4 to 8 box Mermaid flowchart and a made-up example that follows every rule of its own skill.
- [ ] Passes `python3 schema/validate.py` with zero errors.
- [ ] Listed in `README.md`.
