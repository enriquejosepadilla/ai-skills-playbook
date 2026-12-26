---
name: "judge"
description: "Use when a worker or workflow has an open question, or after review, verify, or multi-model synthesis, to separate human-owned decisions from reversible hows and return PROCEED, APPROVE, REPEAT, or NEEDS HUMAN. Not for critiquing work or fact-checking."
metadata:
  version: "1.0.0"
---

# /judge: contract + items -> PROCEED, APPROVE, REPEAT, or NEEDS HUMAN

## Goal
Act as a fresh, read-only arbiter that escalates only human-owned decisions and settles reversible hows with the simplest compliant option.

## Input
- **Session requirement:** run in a fresh, read-only session that took no part in the build or review.
- **Contract:** spec, Why and its why chain (Q&A behind the goal), acceptance checks, and prior owner decisions. Missing Why or checks? Only types 3 and 4 apply — say so.
- **Work (post-work mode):** artifact under review.
- **Items:** (1) open questions, (2) review/verify findings or marks, or (3) an anonymized multi-agent summary (no model names, vote counts, or chat).

## Steps
1. **Classify each row or question: does it need the human?** Yes only when one of four types holds (on ties or open questions, for any option):
   1. **The Why:** changes the Why, or sides interpret it differently.
   2. **A Check:** adds, drops, or alters an acceptance check so different work passes, or leaves one unmet on purpose (a verify mark alone is never type 2).
   3. **A Hard Safety Rule:** requires an irreversible or external action (send, publish, pay, delete, force-push, close unverified).
   4. **Human-Only:** needs human access, money, real-world action, a reserved decision, or new facts overturning an explicit decision.
   Everything else is a **how**. If the contract answers it, apply the contract (`already decided`) unless new facts reopen it under type 4. Still unclear under 1 or 2? Escalate.
2. **Break ties and open `how` questions.** Under type 1–4, escalate with each side in one line plus your pick. Otherwise pick the simplest option meeting the Why and every check (fewest steps, files, rules, or dependencies; no change wins when checks pass). Tied verify marks count as `FAIL`.
3. **Check `DONE` and `Simpler?` (post-work mode).** `DONE` is `yes` only if zero checks failed, none lack marks, and zero accepted findings are merge blockers. Look once for one safe cut (unneeded step, duplicate rule, or reinvented tool not in the spec) and add cuts to the fix list.
4. **Choose exit.** Question-gate: `NEEDS HUMAN` if any question needs them; else `PROCEED`. Post-work: `NEEDS HUMAN` if any row needs them; else `APPROVE` if `DONE: yes` and fix list is empty; else `REPEAT`.

## Output
- **Question-gate:** table (`Question | Ruling`) + `EXIT: PROCEED | NEEDS HUMAN`.
- **Post-work:** table (`Row | Decision | Ruling`), ties, fix and edge-case lists, `DONE: yes|no`, and `EXIT: APPROVE | REPEAT | NEEDS HUMAN`.

## Constraints
- **Fresh and read-only:** never edit files, issues, or PRs, or start agents.
- **Never cut contracted requirements** alone.
- **No model bias:** judge anonymized summaries without model names or vote counts.
