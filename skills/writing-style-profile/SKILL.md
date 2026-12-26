---
name: "writing-style-profile"
description: "Use when turning your writing samples into a short style profile, drafting in your voice, or updating the profile from edits. Not for copying someone else's voice, guessing without samples, or auto-sending messages."
metadata:
  version: "1.0.0"
---

# /writing-style-profile: real samples -> voice profile, drafts, and updates

## Goal
Turn pieces someone actually wrote into a short profile of observable habits, draft in their voice for the right format and reader, and improve the profile from their edits.

## Input
- **Build:** at least 5 real pieces written by the person, labeled by format (**email**, **chat**, **long writing**) and **audience** (who it is for). Fewer than 5? Ask for more and stop.
- **Draft:** approved profile, facts to include, format, and audience.
- **Update:** approved profile, AI draft, and edited version.

## Steps
1. **Check sample count.** Require at least 5 real pieces by the person; if fewer, ask for more and stop.
2. **Strip private details.** Remove names, contact info, places, employers, dates, and identifying quotes before writing any rule.
3. **Measure countable habits.** Record only patterns you can count or point at: sentence and paragraph length, greetings, sign-offs, punctuation counts (contractions, em dashes, exclamation marks), capitalization, and layout (headings, lists). Never use tone adjectives like "warm" or "punchy."
4. **Split by format and reader.** Group habits under **Email**, **Chat**, and **Long writing**, noting audience shifts. Mark unsampled formats or readers as *not yet sampled*.
5. **Get a yes to save.** Show the proposed profile and wait for an explicit **yes** before saving.
6. **Draft and hold.** Follow the matching format and audience rules using only given facts. Never send or post without an explicit **yes** on the final text.
7. **Update from edits.** List concrete changes from the person's edit, propose matching profile updates with nothing private, and wait for an explicit **yes** before changing the profile.

## Output
- **Profile:** short Markdown file of countable habits by format and audience, free of private details.
- **Draft:** text matching the format and audience, held for review.
- **Update:** proposed rule changes from edits, applied only after a yes.

## Constraints
- **Minimum 5 samples:** stop if fewer than 5 real pieces are supplied.
- **Observable habits only:** use counts, lengths, and structures—never adjectives.
- **Separate formats and readers:** keep email, chat, and long writing distinct and note audience shifts.
- **Zero private details:** keep names, places, employers, dates, and identifying quotes out of the profile.
- **Explicit yes required:** ask before saving or changing the profile, or sending any draft.
