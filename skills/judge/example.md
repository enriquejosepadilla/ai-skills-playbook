# Example: /judge

## When to reach for it
When an autonomous agent stalls on a mid-run question or gets conflicting review notes and you want only real scope, safety, or why decisions escalated to you.

## Flow
```mermaid
flowchart LR
    A["Read contract and items blind"] --> B{"Type 1-4: Why, Check, Safety, Human-Only?"}
    B -->|Yes| C["Flag row as NEEDS HUMAN with quote"]
    B -->|No| D["Settle as how: apply contract or pick simplest"]
    C --> E["Emit table and EXIT: NEEDS HUMAN"]
    D --> F["Emit table and EXIT: PROCEED, APPROVE, or REPEAT"]
```

## Input
> **Mode:** Question-gate
> **Contract Why:** Let book club members browse past club picks online with zero monthly hosting cost.
> **Acceptance checks:** Static HTML page; lists title, author, and month read; no member emails published.
> **Open questions from builder:**
> 1. "Should I format the book list with a `<table>` or CSS grid cards?"
> 2. "Can I add a 'Suggest a book' form that emails the organizer via a $10/month mail API?"

## Output

| Question | Ruling |
| --- | --- |
| 1. `<table>` vs. CSS grid cards? | `how` — Pick `<table>`: simpler markup, fewer CSS rules, meets every check. |
| 2. Add a "Suggest a book" form using a $10/month mail API? | Type 1 (Why) & Type 4 (Human-Only / money) — Contract Why requires "zero monthly hosting cost" and adds scope outside the contract. |

`EXIT: NEEDS HUMAN`

## It's working if
Agents stop interrupting you over formatting and library trivia while immediately pausing whenever a choice touches scope, money, or safety.
