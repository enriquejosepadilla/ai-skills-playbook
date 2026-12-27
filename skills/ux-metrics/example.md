# Example: /ux-metrics

![Doodle of what ux-metrics does](doodle.png)

## When to reach for it
Before writing a single line of analytics code or spinning up an LLM judge, so you measure only signals that will actually change a workflow or prompt.

## Flow
```mermaid
flowchart LR
    A["Name decision + primary UX angle"] --> B["Pick 1-2 metrics + 1-2 guardrails"]
    B --> C["Split deterministic Quant vs. 10-20 miss Qual"]
    C --> D["Pre-register Action Rule: If X, change Z"]
    D --> E["Attach explicit data & privacy boundary"]
    E --> F["Stop: output plan only, run no scripts"]
```

## Input
> "Our book club newsletter's AI assistant drafts discussion questions from chapter notes, and organizers keep rejecting them. Should we rewrite its prompt? We'd be happy if they used at least half, with spoiler complaints on no more than 1 in 10 used questions. Look at the last 6 months. You may use `questions.csv` (columns `question`, `verdict`, `spoiler_complaint`) and the chapter notes, but not member emails."

## Output
```markdown
# UX Measurement Plan: Book Club Discussion Questions

**Goal & Angle:** Decide whether to rewrite the prompt. Angle: AI/Intelligence, because the problem is how well the questions fit.

**Input -> Output -> Improvement Target:** chapter notes -> drafted questions -> organizers use at least half.

**Primary Metrics (1-2) & Guardrails (1-2)**
Signal: an organizer uses the drafted question.

| | Metric | Unit | Window | Denominator | Limit |
| --- | --- | --- | --- | --- | --- |
| Primary | % of questions used | question | last 6 months | questions with a verdict | at least 50% |
| Guardrail | % of used questions with a spoiler complaint | used question | last 6 months | used questions with `spoiler_complaint` filled in | at most 10% |

The guardrail catches rubber-stamping: if organizers approve questions without reading them, spoiler complaints should rise.

**Technique Split (Quant / Qual)**
- Quant: count both metrics from `questions.csv`. Report blank fields separately. A zero denominator is `undefined`.
- Qual: read 10 to 20 rejected questions beside the chapter notes and tag why each one failed. Allow "just taste" and `unknown`. Fewer than 10? Read them all and say so.

**Action Rule:** If fewer than 50% of questions are used, or more than 10% of used ones draw a spoiler complaint, change the prompt to fix the most common tagged failure.

**Data Sources & Privacy Boundary:** Allowed: `questions.csv` and the chapter notes. Excluded: member emails, secrets and confidential data.
Assumption: a question counts only once it has a verdict.
```

## It's working if
Vanity dashboards disappear, every metric ties to a concrete decision rule, and nobody builds an automated LLM grader before reading 10 real failures.
