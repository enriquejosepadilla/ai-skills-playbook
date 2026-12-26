---
name: "kiss-it"
description: "Use when asked /kiss-it or 'keep it simple', during a spec review before building, or after a review failure, failed test, or bug before patching. Not for finding root causes, broad critiques, or verifying completion."
metadata:
  version: "1.0.0"
---

# /kiss-it: spec or failure -> simpler design

## Goal
Apply [KISS](https://en.wikipedia.org/wiki/KISS_principle) and Gall's law ([Systemantics](https://en.wikipedia.org/wiki/Systemantics)) to cut spec bloat before building and stop patch-on-patch machinery after failures.

## Input
- **Mode 1 (pre-build):** a draft spec with its goal and why.
- **Mode 2 (post-failure):** a review failure, bug, or failed test with the proposed fix.
- Missing the goal or failure details? Ask first.

## Steps

### Mode 1: On a spec (before building)
1. State the goal and why in one line each. Cannot explain why a part exists? Treat it as unsure before cutting.
2. Check each part in strict order and stop at the first "yes":
   1. **Delete:** can it go without losing data or dropping a stated requirement?
   2. **Reuse:** can git, an OS tool, a CLI, or something existing do it?
   3. **Simplify:** keep data safety and stated requirements while simplifying *how* it works (plain files over custom databases, git history over custom rollback, smaller v0, placeholder data).
   4. **Add:** keep only when 1 through 3 are "no".
3. Emit the cut list and simpler spec.

### Mode 2: On a failure (review failure, bug, or failed test)
1. **Check the bar:** fix real bugs, not imaginary perfection. Not a real bug? Call `simplify` and drop the guard.
2. **Apply the stop rule:**
   - Edge case failed twice -> stop patching, return a clear error, and list under `## Edge cases`.
   - Core blocker failed twice -> stop patching and redesign simpler.
3. **Inspect for machinery:** does the fix add guards, retries, locks, journals, or state machines? Delete or reshape so that failure cannot happen.
4. Emit the `patch` vs. `simplify` call.

## Output
- **Mode 1:** `Goal` (1 line), `Why` (1 line), `Cut list` (`Part | Delete / Reuse / Simplify / Add | Why` — only those four labels), and `Simpler spec`.
- **Mode 2:** `Call: patch | simplify`, `Why` (1 line), and `Next` (exact delete/reshape or minimal patch).

## Constraints
- **Simplest wins:** test delete and reuse before adding guards, retries, or state.
- **Never weaken safety or requirements:** preserve data safety, stated requirements, real bug fixes, and hard safety rules; simplify *how* they work without swapping automated steps for manual workarounds.
- **No "one tiny guard" loophole:** two failures on a core blocker force redesign; two tries on an edge case stop with a clear error.
- **Strict scope:** judge simplicity only; never hunt bugs, critique broadly, or verify completion.
- **When unsure:** ask one question before approval; after approval, pick the simpler option and note it.
