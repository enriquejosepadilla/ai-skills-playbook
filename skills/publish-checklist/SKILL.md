---
name: "publish-checklist"
description: "Use when publishing or cross-posting a finished creative piece across one or more public channels with a single exact preview, idempotent submission, and live verification. Not for drafting or editing copy, designing graphics, or analytics."
metadata:
  version: "1.0.0"
---

# /publish-checklist: finished piece -> verified live posts + receipt

## Goal
Ship a finished piece across chosen public channels with one consolidated approval preview, zero silent edits, no duplicate posts, and verified live links.

## Input
A completed handoff package: final versioned text and media files, approval dates, fact-check proof, consent notes, and the exact list of target channels. Anything missing or unapproved? Return one consolidated fix list to the creator and stop — never rewrite words or edit media during publishing.

## Steps
1. **Audit the handoff first.** Verify all files, links, privacy checks, approvals, and absence of placeholder text (`TBD`, `[SLOT: ...]`). Confirm any personal caption is verbatim from the author. If the piece is marked `skipped`, stop unless explicitly re-requested.
2. **Build the channel receipt list.** Create one row per chosen channel — never add channels. Load only those channels' runbooks. Any channel lacking a tested runbook becomes `Manual` (owner posts directly).
3. **Prep private drafts (optional).** Complete pre-publish prep (upload media to private drafts, check crops and link previews) without publishing anything publicly.
4. **Show one consolidated preview and wait for one yes.** Present each channel's exact final text, media, cropped cover, links, account, settings, `Manual` steps, and a privacy check line. Ask once: *"Publish this exact version and close once every channel is Live or Skipped?"*
   - Wait for explicit approval. Any edit returns to the creator for a new approval (only live cross-links may fill slots named in the preview).
   - Every channel `Manual`? Deliver the package and ask the owner to reply `"posted"` for live verification.
5. **Post idempotently.** Verify it is not already live and still matches the preview. If the UI adds an unexpected prompt, keep the approved version or stop. Submit **once**. On timeout or ambiguous result, check live state first — **never blind-resubmit**.
6. **Verify every post live.** Check automated, manual, and ambiguous rows live (account, text, links, media, cover). Any mismatch stays `Unclear` until fixed (editing a live post requires explicit approval). Save every live URL.
7. **Close cleanly.** Only when every row is `Live` or `Skipped` (and all other checklist items are met with proof), record links and close. Leave any `Manual` or `Unclear` row open with exact next steps.

## Output
One channel receipt table (`Channel | State | Live URL or Next Step`), using only states `Live`, `Skipped`, `Manual`, or `Unclear`.

## Constraints
- **Never edit copy or media** inside the publishing step.
- **One exact preview, one explicit yes:** never publish publicly without approval on the exact text and media.
- **Idempotent submission:** never double-post on timeout; always check live state first.
