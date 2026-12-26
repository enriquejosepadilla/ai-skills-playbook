---
name: "essay-draft"
description: "Use when drafting or revising a long-form essay or newsletter post from a premise and supporting claims so readers finish and respond with their own ideas. Not for platform formatting, fact-checking claims, or publishing."
metadata:
  version: "1.0.0"
---

# /essay-draft: essay contract -> unite-first draft + Ask Author list

## Goal
Draft or revise an essay that hooks readers in sentence one, challenges ideas rather than people, leaves clear slots for the author's own stories and humor, and invites thoughtful pushback.

*Acknowledgments:* General essay-craft inspiration from Adam Mastroianni's [28 slightly rude notes on writing](https://www.experimental-history.com/p/28-slightly-rude-notes-on-writing); all rules below are written in original wording.

## Input
An essay contract containing:
- **Premise:** one-sentence arguable claim.
- **Supporting claims:** points backing the premise (taken as given inside this skill).
- **Why:** why the author cares about the question.
- **Existing draft (optional):** text to revise.
Missing the premise or supporting claims? Stop and ask for them in one line.

## Steps
1. **Check the premise.** Confirm the premise stakes out an arguable claim a thoughtful reader could disagree with, rather than merely naming a subject area. If it reads like a broad subject heading, draft anyway and flag it in **Ask Author**.
2. **Apply the unite check.** Aim strictly at ideas, habits, and systems — never attack people or groups. Present the strongest fair case for the opposing view ([steelmanning](https://en.wikipedia.org/wiki/Straw_man#Steelmanning)). Name shared ground from the contract (or ask the author). Strip cynicism and blanket negativity.
3. **Open directly on the tension.** Cut preamble and throat-clearing. Start sentence one on the core tension, the main claim, or a `[SLOT: ...]` for the author's concrete scene. Write one focused section per claim. Wherever a personal story, lived example, joke, or sharp aside belongs, insert `[SLOT: what goes here]` and add a matching one-line question to **Ask Author**.
4. **Run a reader-confusion pass.** Re-read as a skeptical first-time reader. Mark every spot where someone might ask "what do you mean by that?", clarify it in the draft or flag it, and list each spot.
5. **Close with an open question.** End with one genuine question inviting readers to test the claim against their own experience.

## Output
Three Markdown sections:
1. **Draft** with explicit `[SLOT: ...]` placeholders.
2. **Ask Author:** one-line questions for every story, humor, or taste slot (plus any premise flag).
3. **Checklist:** brief notes on premise, unite check, closing question, and every confusion spot fixed or flagged.

## Constraints
- **Taste belongs to the author:** never invent a personal story, anecdote, joke, or opinion on their behalf.
- **Unite, never divide:** zero lines mocking or attacking people or groups.
- **In-scope only:** never fact-check claims (treat as given), never format for a specific publishing platform, and never publish.
- **Working version only:** treat every draft as an honest version to revise, never a final artifact.
