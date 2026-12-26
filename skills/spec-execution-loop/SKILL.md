---
name: "spec-execution-loop"
description: "Use when running a hands-off build, verify, and judge loop on an already-approved spec with testable acceptance criteria. Not for unsettled ideas, drafting a spec, open-ended multi-model brainstorming, or quick 1-2 line edits with no spec."
metadata:
  version: "1.0.0"
---

# /spec-execution-loop: approved spec -> verified result

## Goal
Execute an approved spec by separating the coordinator, a fresh builder, a question judge, and a different-model zero-context verifier within a retry cap.

## Input
- **Dependencies:** chains `/verify`, `/judge`, `/kiss-it`, and `/multi-model-spin`, and requires fresh isolated sessions across at least two distinct models (so the verifier differs from the builder).
- **Contract:** an approved spec with a settled **Why** and testable **Exit Criteria**. Missing or unsettled? Stop and route to `/ideate` or `/spec`.
- Tiny 1–2 step private edit with no spec? Skip this loop, build directly, and run `/verify` once.

## Steps
**This coordinator drives and never builds.** Spawn a fresh session per role (never resume). Track `failures` (max 5 + help + 1 final try) and `questions` (max 3).

1. **Step A — Fresh Builder.** Pass only the contract, workspace pointers, prior judge rulings, or latest fail table. Instruct: build strictly to contract; never run `/verify`; obey hard safety rules. Try minor edge cases at most twice, return a clear error, and list under `## Edge cases`. Escalate privacy, money, deletion, or external risks immediately. On other roadblocks, finish remaining work first, then return `STATUS: QUESTION` with unlabeled `Option A` / `Option B` tradeoffs (no recommendation). Else return `STATUS: DONE` with pointers.
2. **Step B — Question Gate (`STATUS: QUESTION`).** Increment `questions` (`> 3` -> stop and escalate). Strip recommendations and run a fresh `/judge` (question-gate mode) on another model.
   - `PROCEED`: record the one-line ruling and return to Step A on the next eligible model.
   - `NEEDS HUMAN`: finish any unblocked work, ask the owner once with your pick, record the answer, and return to Step A.
3. **Step C — Zero-Context Verification (`STATUS: DONE`).** Run fresh zero-context `/verify` on a **different model** than the builder, passing only contract, work, and evidence pointers.
   - `PASS`: report completion with the proof line.
   - `FAIL`: increment `failures`. After failure 2, run `/kiss-it` Mode 2 to simplify rather than patch. After failure 5, run `/multi-model-spin` across other available models (with only two, two runs each) for one recovery plan, build once more (6th try), and stop/escalate if it fails. Otherwise rotate models and return to Step A with the fail table.
   - `CAN'T VERIFY`: run fresh `/judge` (post-work mode) on a third session; follow `NEEDS HUMAN`, `APPROVE` (report unclosed), or `REPEAT` (counts as a failure).

## Output
Closing receipt: What, Why, any Risks, the verifier's `Proof:` line, and which models built and verified.

## Constraints
- **Sequence only:** chain `/verify`, `/judge`, `/kiss-it`, and `/multi-model-spin` without copying their rules.
- **No self-verification:** verifier must be a fresh session on another model.
- **Interrupt the human only** on `NEEDS HUMAN`, a safety risk, retry cap, or completion.
