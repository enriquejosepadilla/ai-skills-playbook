---
name: "chat-history-import"
description: "Use when importing an export of past AI chats or notes into a two-layer personal archive (raw private archive plus distilled headline index). Not for summarizing a single pasted chat, scraping live web apps, or editing a core user profile."
metadata:
  version: "1.0.0"
---

# /chat-history-import: raw export -> screened archive + headline index

## Goal
Migrate messy chat or note exports into a clean private raw archive and a compact, quote-verified headline index without leaking secrets or cluttering active notes.

## Input
A local export folder or archive (chat export JSON, Markdown notes export, etc.) plus paths to your private raw archive and distilled notes repository. Missing export or destinations? Ask and stop.

## Steps
1. **Inspect and report before touching files.** Count conversations or notes, report the date range and formats, note what will be skipped by default (images, binary attachments), and **stop for approval**.
2. **Normalize with a pluggable extractor.** Convert the source export into one uniform record shape (date, title, messages separated by `user` vs. `assistant`). For a new source format, write a dedicated extractor while keeping the rest of the pipeline identical.
3. **Run a 20-item pilot end-to-end.** Process ~20 conversations through screening, headline extraction, quote verification, and safety scans. Show the owner the real output and **wait for approval** before running the rest.
4. **Process in monthly batches.** One batch per commit so anything can be reviewed or rolled back cleanly:
   - **What counts as a headline:** ideas, concrete decisions, past projects, lessons learned, recurring themes (needs 2+ separate sources), and questions (filed as questions, never as beliefs). Skip routine chatter — skipping most chats means the filter is working.
   - **User words only:** extract headlines strictly from the user's own messages (verify exact quotes); assistant replies are context, never the user's view.
   - **Privacy and redaction:** withhold confidential work chats completely; redact passwords, tokens, sign-in links, emails, phone numbers, and account IDs; flag sensitive personal topics with neutral filenames and general labels; omit other people's names from the distilled index.
   - **Safety scan every batch:** never weaken a scan for false positives; log reviewed false alarms explicitly with a reason.
5. **Leave core profile untouched.** Offer evidence-backed suggestions for the user's top-level bio/preferences file separately and let them edit it directly.

## Output
One concise summary: counts by outcome (imported, skipped, withheld), landing paths, commits created, safety-scan status (must print zero unresolved hits), and any decisions waiting on the owner.

## Constraints
- **Two gates mandatory:** pause after inspection (Step 1) and after the 20-item pilot (Step 3).
- **Local exports only:** never scrape or modify a live workspace without explicit request.
- **No secrets or confidential work data** in either repository.
- **Never edit the owner's core profile file** automatically.
