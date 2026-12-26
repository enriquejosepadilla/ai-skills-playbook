---
name: "spec"
description: "Use when you have a settled What and Why to turn into a proportional How (spec or contract) before building. Not for unsettled whys, approved specs ready to execute, factual Q&A, or quick-parking a rough idea."
metadata:
  version: "1.0.0"
---

# /spec: settled What + Why -> proportional contract

## Goal
Turn a clear What and settled Why into a proportional, testable specification without over-engineering small changes or under-specifying risky ones.

## Input
A clear **What** and settled **Why** (carry any supporting why chain, Stakes, or Inversion verbatim).
- Missing, fuzzy, or tangled Why? **Stop immediately** and ask for a settled What + Why before drafting anything.

## Steps
1. **Pick ceremony level by stakes.**
   - **Light (default — small, private, reversible):** inspect existing project context, draft recommended answers directly into a lean spec in one turn, and end with `"What else?"`.
   - **Full (high-stakes — public, irreversible, money/security/permissions, or external recipients):** ask unanswered questions one at a time (each with a recommendation tied to the Why), ending with `"What else?"`, before drafting.
2. **Cover the universal questions** (plus any output-type questions for skills, workflows, or code):
   - **Audience:** who reads or runs this (human, zero-context agent, or both)?
   - **Inputs, output & side effects:** exact inputs, output destination, and anything external or irreversible.
   - **Small live test:** one real check that proves it works on day one.
3. **Carry standing rules silently.** Read project-wide safety, formatting, or style rules and carry them into **Constraints** without re-asking settled questions.
4. **Draft the contract.** Include: `Why`, `Friction Fixed`, `Exit Criteria` (2 to 5 testable checkboxes, including one small live test), `Input`, `Task`, `Output`, `Non-Goals`, `Constraints`, `Scope Cut` (smallest v0), and `Failure Cases & Guards` (Full mode adds a failure-modes table and riskiest-assumption test). Remove all template comments.
5. **Teach-back (Full mode only).** Have a fresh zero-context session restate the Why and spec and list every guess it had to make. Close ambiguities before presenting.
6. **Approval gate and save.** Show the spec and wait for explicit approval. Once approved, save to `<target-folder>/spec-vN.md` (next free version, never overwriting) or the linked task.

## Output
One clean Markdown spec contract sized to stakes (`Light` or `Full`), paused at the approval gate until confirmed.

## Constraints
- **Never invent a missing Why** and never build or execute inside `/spec`.
- **Standalone:** never invoke another skill during drafting.
- **No silent overwrites:** always save new specs as the next version number.
- **Zero-context clarity:** a fresh implementer must be able to build strictly from the spec without reading the conversation.
