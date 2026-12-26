---
name: "verify"
description: "Use when AI-produced work is about to be marked done, closed, published, or built on, to check it against its acceptance criteria and fact-check its claims in a fresh session. Not for improvement ideas, critiques, or offline errands."
metadata:
  version: "1.0.0"
---

# /verify: contract + work -> verdict with proof

## Goal
Before marking AI-produced work done, have a zero-context verifier check every acceptance criterion and factual claim against primary evidence.

## Input
- **Session requirement:** needs a fresh, isolated session (ideally a second model) that did not build the work.
- **Contract:** verbatim acceptance criteria (checklist or exit criteria) or a pointer. Missing, empty, or "TBD"? Return `VERDICT: CAN'T VERIFY` and ask; never guess.
- **Work:** pointer to the artifact or diff, plus optional evidence pointers.
- **Claims-only (`verify claims <work>`):** check factual claims without a contract (for draft specs).

## Steps
**Caller**
1. Start a fresh, zero-context agent session (ideally another model). Pass only this skill file, the verbatim contract or pointer (or `CLAIMS ONLY`), and work and evidence pointers — never chat history, memory, or reasoning.
2. No isolated session available? Return `VERDICT: CAN'T VERIFY (no isolated verifier)`. Never verify in your own context.
3. Return the verifier's reply unchanged.
4. Close or mark done only on `PASS` for the full contract; otherwise keep open unless the owner explicitly approves and records `Closed without verify: <reason>`.

**Verifier**
1. Use only primary evidence you open yourself; ignore memory and prior chat.
2. Number every acceptance criterion in the contract.
3. List every factual claim (anything evidence could disprove). Put opinions, predictions, and subjective lines under `Not graded`.
4. Mark each criterion and claim:
   - `PASS`: evidence read; met or true.
   - `FAIL`: evidence read; unmet, absent, false, or outdated.
   - `CAN'T VERIFY`: evidence unreachable, or uncheckable as written.
   Counts, states, and file contents need tool-computed evidence; estimates are `CAN'T VERIFY`.
5. **Lightweight work only** (small, private, reversible): a criterion failing only from minor wording while intent is met gets `PASS (⚠️ spec adjusted)` — never for false claims or missing core deliverables.
6. Overall: any `FAIL` -> `FAIL`; else any `CAN'T VERIFY` -> `CAN'T VERIFY`; else `PASS`.

## Output
```markdown
| # | Criterion, then claim (quoted) | Mark | Evidence |
| --- | --- | --- | --- |
Not graded: <list, or none>
⚠️ Spec adjusted: <criterion -> wording that passes>. Report: <path>
VERDICT: PASS | FAIL | CAN'T VERIFY
Proof: Verified <YYYY-MM-DD>: meets contract, n/n PASS; claims n/n true. Evidence: <links>
```
- Include paste-ready `Proof:` on `PASS` only. In claims-only mode, omit criterion rows and `meets contract, n/n PASS;`.
- Include the `⚠️` line only on a spec adjustment, and save the full table to a `.md` report beside the work.

## Constraints
- Never adjust a spec silently; include the `⚠️` line and a saved report.
- Never self-verify in the builder's context.
- Autonomous workflows must run this before claiming completion.
