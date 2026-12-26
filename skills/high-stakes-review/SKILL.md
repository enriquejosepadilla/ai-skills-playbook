---
name: "high-stakes-review"
description: "Use when preparing or scrutinizing a memo, deck, email, contract summary, or proposal for an external professional such as an investor, lawyer, founder, or client. Not for private notes, code reviews, casual chat messages, or internal skill editing."
metadata:
  version: "1.0.0"
---

# /high-stakes-review: external draft -> verified preview + claims ledger

## Goal
Turn an external-facing draft into a plain, honest preview that answers a skeptical reader's doubts and backs every factual claim with primary evidence.

## Input
- **Dependencies:** chains `/kiss-it`, `/review`, and `/verify`, and requires a fresh isolated agent session (ideally a second model) for independent claim verification.
- **Work:** the draft document, deck, email, or memo (work on a copy, never overwrite the original).
- **Lens:** `investor`, `lawyer`, `founder`, or `custom` (for another named reader). Missing the lens? Pause and ask only: "Who will read this (investor, lawyer, founder, or someone else)?"
- **Optional:** primary source files, and a `jargon-exception` flag allowing only necessary domain terms.

## Steps
Note the start time and work on a copy.

1. **Clarity and honesty (`/kiss-it` Mode 1).** Pass a brief outline of purpose, reader, and required points through `/kiss-it` Mode 1 and apply the simpler structure. Cut hype. Replace acronyms and jargon with plain English unless `jargon-exception` covers them. Separate verified facts from explicitly labeled beliefs, estimates, and projections — never invent beliefs or numbers.
2. **Independent skeptical critique (`/review`).** Run `/review` on the revised draft using the chosen reader lens, then apply fixes before verification:
   - `investor`: gaps in the core thesis, unbacked numbers, and whether the main argument lands on a quick skim.
   - `lawyer`: exact dates and commitments, overly broad promises, intellectual-property or compliance exposure, and accurate legal wording.
   - `founder`: concrete customer value, hand-waving claims, and honest trade-offs.
   - `custom`: the three toughest questions this specific reader will ask first.
3. **Full factual audit (`/verify` claims-only).** Run a fresh zero-context `/verify` in claims-only mode across the entire revised copy (including numbers inside estimates) with primary source pointers. Mark `CAN'T VERIFY` and unchecked facts as `UNVERIFIED` in the **Claims Ledger**. Any `FAIL` or `UNVERIFIED` counts as one failure. After a failure, either verify with a primary source, explicitly label a sourced estimate, or cut the claim, then re-verify the whole copy. After failure 2, simplify aggressively; after failure 5, seek multi-model help for one 6th pass; hard-stop after failure 6. Never relabel a falsehood as opinion.

## Output
Return `PASS` or `STOP`, elapsed time, the exact final preview, the numbered **Claims Ledger** (`# | Claim | Mark | Evidence`), and the unchanged verifier reply. `PASS` requires zero `FAIL` or `UNVERIFIED` factual claims on that exact copy.

## Constraints
- **Sequence only:** chain `/kiss-it`, `/review`, and `/verify` in order without copying their internal rules or skipping steps.
- **Stop at preview:** never send, publish, or share externally without explicit owner approval on the exact verified preview.
- **Never ship unverified:** any unresolved `FAIL` or `UNVERIFIED` claim forces `STOP`.
