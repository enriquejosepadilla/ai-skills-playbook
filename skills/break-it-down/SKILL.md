---
name: "break-it-down"
description: "Use when a task leaves a batch of open decisions, review findings, or questions for a person to settle one at a time. Not for ranking what to work on next, deciding whether human input is needed at all, or a single yes/no question."
metadata:
  version: "1.0.0"
---

# /break-it-down: pile of decisions -> one settled question at a time

## Goal
Turn an overwhelming list of open decisions into one crisp, recommendation-first question per turn, applying each choice before moving to the next.

## Input
A list of open decisions, review findings, or unresolved choices for the owner. Missing the list? Ask which decisions to break down and stop. Unsure whether the owner needs to decide them at all? Separate human decisions from reversible hows first.

## Steps
1. **Group by topic and drop settled hows.**
   - Cluster related decisions together so context stays intact.
   - Remove reversible implementation details already decided by existing project rules, apply them yourself, and note them in one brief line.
2. **Ask one question per turn.**
   - Walk topic by topic, showing progress (for example `1/4`).
   - Present one crisp question (under 140 characters, ending in `?`) with **2 to 4 short options**, **your recommended choice first** with a brief reason for each option.
   - Stop and wait for the owner's reply.
3. **Record and act before moving on.**
   - Log the owner's answer cleanly in one line.
   - Apply any reversible choice immediately **before** asking the next question. Protected actions (deleting, overwriting, sending, publishing, spending) still require explicit approval on an exact preview.
   - Re-evaluate later recommendations if this answer changes them.
4. **Close with a one-line summary.**
   - After the final answer, post one line summarizing all settled choices plus any reversible items you handled automatically.

## Output
- Per turn: one topic-grouped question with progress (`k/N`), 2 to 4 short options (recommendation first), followed by one logged answer and action.
- At completion: one-line summary of every settled decision.

## Constraints
- **Strictly one question per turn:** never bundle two or more decisions into a table, list, or multi-question prompt.
- **2 to 4 options cap:** never show 5+ options; curate the best 2 to 4 (the owner can always reply in their own words).
- **Act before advancing:** never ask question `k + 1` until decision `k` is recorded and handled.
- **Skip settled trivia:** never ask about reversible details already covered by existing rules.
