---
name: "change-delivery-pipeline"
description: "Use when building or refactoring a reusable workflow, skill, automation, or system rule end-to-end from rough idea to verified pull request. Not for quick 1-2 line typo fixes, standalone writing drafts, or ad-hoc questions."
metadata:
  version: "1.0.0"
---

# /change-delivery-pipeline: idea -> verified change

## Goal
Deliver verified system changes end-to-end with one approval gate, cross-model checks, and bounded retries.

## Input
- **Dependencies:** chains `/ideate`, `/what-am-i-missing`, `/multi-model-spin`, `/spec`, `/can-we-do-this-better`, `/kiss-it`, `/verify`, and `/judge`, and requires at least two distinct models across isolated sessions.
- **Request:** the change description and type (`skill`, `workflow`, `automation`, or `rule`). Uncertain type? Confirm in Step 1.

## Steps
Start a timer and run every step in order. Never skip steps. Select at least two distinct eligible models (A and B) for cross-checking; route ties or scope/how disputes to a fresh `/judge` session (escalate only on `NEEDS HUMAN`).

1. **Refactor audit (existing pieces only).** Check the existing artifact against its template and carry every existing safety guard into Must-not-break criteria first.
2. **Settle Why and check prior art.** Run `/ideate` to lock a confirmed Why Summary. Run `/what-am-i-missing` once (or reuse fresh findings) so existing tools inform Step 3.
3. **Draft, upgrade, simplify, and fact-check the spec.** Use `/multi-model-spin` (A and B) to draft `/spec` (Full mode whenever hard safety rules or external actions apply). Run `/can-we-do-this-better` and `/kiss-it` Mode 1 on the draft, then run `/verify` (claims-only) on every factual claim in the spec. Fix any false facts before presenting. Show the owner the clean spec, upgrades (or `None`), cuts, and any `NEEDS HUMAN` items. Stop and wait for explicit approval, then save `spec-vN.md`.
4. **Build and cross-model review.** Assign Model A to build strictly to the approved spec and Model B to review the exact head commit before merge. Record non-blocking notes under `## Edge cases`.
5. **Double independent verification.** Run fresh zero-context `/verify` on **both** Model A and Model B against the identical contract and artifact.
   - Both `PASS` -> ready to ship.
   - Both `FAIL` -> go to Step 6.
   - Split verdict -> send an anonymized verdict summary to fresh `/judge`; `REPEAT` -> Step 6. Unresolved `CAN'T VERIFY` -> stop and report. Never ship on one `PASS`.
6. **Bounded retry loop.** Count each failed version (both verifiers together = one version). After failure 2, run `/kiss-it` Mode 2 to simplify instead of patching. Repeat Steps 4–5 with fresh checkers. After failure 5, run `/multi-model-spin` across other available models (with only two, two runs each) for one final 6th attempt. Stop and report after failure 6.

## Output
Pull request link (or delivery receipt), elapsed time, judge exits, both verify proofs, and any edge cases logged.

## Constraints
- **Sequence only:** chain existing skills verbatim; never copy sub-skill rules into this file.
- **One approval gate:** do not interrupt between spec approval and completion except for safety risks, `NEEDS HUMAN`, or retry cap.
- **No silent shortcuts:** never merge without cross-model review and double `PASS`.
