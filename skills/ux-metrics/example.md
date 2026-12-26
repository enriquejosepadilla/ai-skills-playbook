# Example: /ux-metrics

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
> "Our neighborhood book club's AI newsletter assistant suggests 3 discussion questions each month, and organizers keep rejecting them. What should we measure before rewriting the prompt?"

## Output
```markdown
### UX Measurement Plan: Book Club Discussion-Question Suggestions
- **Goal & Angle:** Decide whether to rewrite the question-generator prompt · Angle: **AI/Intelligence** (evaluates suggestion fit).
- **Input -> Output -> Optimization Goal:** Book notes -> 3 draft questions -> higher first-draft adoption without organizer fatigue.
- **Primary Metrics & Guardrails:**
  - *Primary:* `% suggestions adopted as-is or lightly edited` (unit: suggestion, window: last 6 months, denom: resolved suggestions with organizer verdict, target: >= 60%).
  - *Guardrails:* `organizer rewrite minutes/month` (limit: <= 15 min); `% months with >= 1 question adopted` (prevents blind zero-edit acceptance or abandonment).
- **Technique Split:**
  - *Quant:* Deterministic counts from `newsletter-log.csv` (`total suggestions`, `resolved`, `adopted`, `rejected`; exclude missing verdicts; zero denominator = `undefined`).
  - *Qual:* Read 10–20 rejected suggestions and tag evidence-backed failure modes (too spoiler-heavy, too generic, off-theme, valid taste preference). If < 10 exist, flag shortfall and defer any automated grader.
- **Action Rule:** If >= 4 of 10 sampled rejections cite spoilers or generic phrasing, add an explicit spoiler-free constraint and chapter-grounding step to the prompt.
- **Data Sources & Privacy Boundary (downstream only):** Permitted: `newsletter-log.csv` and draft files. Excluded: private member emails, attendance notes, and credentials.
```

## It's working if
Vanity dashboards disappear, every metric ties to a concrete decision rule, and nobody builds an automated LLM grader before reading 10 real failures.
