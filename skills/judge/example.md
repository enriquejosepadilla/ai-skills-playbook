# Example: /judge

![Doodle of what judge does](doodle.png)

## When to reach for it
When an autonomous agent stalls on a mid-run question or gets conflicting review notes and you want only real scope, safety, or why decisions escalated to you.

## Flow
```mermaid
flowchart LR
    A["Read contract and items blind"] --> B{"Type 1-4: Why, Check, Safety, Human-Only?"}
    B -->|Yes| C["Escalate: each side in one line plus a pick"]
    B -->|No| D["Settle as how: apply contract or pick simplest"]
    C --> E["Emit table and EXIT: NEEDS HUMAN"]
    D --> F["Emit table and EXIT: PROCEED, APPROVE, or REPEAT"]
```

## Input
> **Mode:** question-gate
>
> **Why:** Book club members can browse past picks online at no monthly cost.
>
> **Acceptance checks:** (1) one static HTML page; (2) lists title, author and month read.
>
> **Open questions from the builder:**
> 1. "Should the book list be a table or a grid of cards? The cards need an extra stylesheet."
> 2. "Should I add a form so members can suggest books? The mail service costs $10 a month."

## Output

| Question | Ruling |
| --- | --- |
| 1. Table or cards? | A how. Use the table: it meets both checks with one file fewer. |
| 2. Add a suggestion form? | Needs the human: type 1 (it changes "no monthly cost") and type 4 (money). **For:** members can suggest books. **Against:** it costs $10 a month. **My pick:** leave it out. |

`EXIT: NEEDS HUMAN`

## It's working if
Agents stop interrupting you over formatting and library trivia while immediately pausing whenever a choice touches scope, money, or safety.
