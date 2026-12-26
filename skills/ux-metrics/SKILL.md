---
name: "ux-metrics"
description: "Use when deciding what UX or workflow metrics to collect and how to evaluate AI usage habits, workflow friction, model routing, or rejected recommendations before writing analysis code. Not for running scripts, dashboards, daily recaps, or completion checks."
metadata:
  version: "1.0.0"
---

# /ux-metrics: measurement question -> actionable measurement plan

## Goal
Turn a fuzzy measurement question into one compact, reproducible, privacy-safe UX measurement plan with an upfront action rule before running any analysis script.

*Acknowledgments:* Qualitative error-discovery discipline inspired by [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) (Apache-2.0), upfront action rules by [Trystan-SA/product-engineer-skills](https://github.com/Trystan-SA/product-engineer-skills) (MIT), and the four UX measurement dimensions by [zurb/glare-skills](https://github.com/zurb/glare-skills) (no license; rewritten in original wording).

## Input
A measurement question or workflow to evaluate, plus any explicit per-run data permissions. Label assumptions on time window, available fields, and eligible events. Unclear what decision this informs? Ask one question first and stop.

## Steps
1. **Frame the decision and primary UX dimension.** Name the decision this plan informs, trace `input -> output -> improvement target`, and choose one primary angle with a one-line fit:
   - **Behavioral:** choices, actions, and usage habits.
   - **Performance:** latency, turns, retries, effort, or failure rate.
   - **Attitudinal:** reported friction, trust, or perceived quality.
   - **AI/Intelligence:** answer quality, recommendation fit, or routing accuracy.
2. **Choose observable signals, metrics, and guardrails.** Name the signal showing real change, then pick **1 to 2 primary metrics** and **1 to 2 guardrails** (never treat raw agreement as success without guarding against rubber-stamping or shrinking coverage). Define each metric's **unit, window, denominator, and limit**. Cut counts that cannot change a decision.
3. **Split Quant vs. Qual.**
   - **Quant (deterministic counts):** Specify reproducible counts from permitted logs. Keep denominators exact (`% followed recommendation` uses only resolved decisions with a recommendation). Report missing fields separately; leave zero denominators `undefined` (never `0%`).
   - **Qual (error discovery first):** For "why" questions, inspect **10 to 20 real misses** and tag evidence-backed failure modes (allow valid preference differences and `unknown`). Fewer than 10? Inspect them, flag the shortfall, and defer scaling. Propose an LLM judge **only after** recurring failure modes justify scaling.
4. **Pre-register Action Rule and Privacy Boundary.** Write one concrete rule (`If <X> shows <Y>, change <Z>`) and list permitted data sources alongside explicit exclusions (sensitive folders counted only at folder level unless explicitly approved for that run; secrets and confidential data forbidden always).

## Output
One compact Markdown **UX Measurement Plan** with: `Goal & Angle`, `Input -> Output -> Improvement Target`, `Primary Metrics (1-2) & Guardrails (1-2)`, `Technique Split (Quant / Qual)`, `Action Rule`, and `Data Sources & Privacy Boundary`.

## Constraints
- **Planner only:** never read private logs, run scripts, build dashboards, or invoke other skills.
- **Hard caps:** at most 2 primary metrics and 2 guardrails; never propose an LLM judge before manually tagging 10–20 real misses.
- **No regexes** in planned counting logic; use structured fields and plain fixed-text checks.
