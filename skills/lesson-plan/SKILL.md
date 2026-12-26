---
name: "lesson-plan"
description: "Use when someone wants to learn a new topic or revise the goal or lesson count of an existing learning roadmap before starting lessons. Not for running a lesson, quick factual questions, summarizing one link, or making project decisions."
metadata:
  version: "1.0.0"
---

# /lesson-plan: topic -> agreed roadmap with verified public sources

## Goal
Agree on what you will be able to do at the end of a topic before the first lesson, then assemble verified public sources to teach from.

## Input
- A topic and any starter links.
- Target save path for `roadmap.md` (or an existing roadmap to update).
- When changing the goal or lesson count of an existing roadmap, return to Step 2 for approval before searching or editing sources.

## Steps
1. **Assess prior knowledge.** Ask at most three quick questions to see what the learner already knows. Treat anything unmentioned as `untested`, never as a gap.
2. **Propose one visual roadmap and wait.** Show:
   - What the learner can do or explain at the end.
   - Each lesson as one core idea plus `"After this you can..."` (a small topic can be a single lesson).
   - What is skipped as already known.
   **Stop and wait for explicit approval.** Until confirmed, run no searches and edit no files (you may inspect links the learner supplied).
3. **Gather diverse public sources.** Find 6 to 10 public sources (or 3 for a 1–2 lesson plan): learner's links first, then a balanced mix of articles, reference docs, videos with captions, and papers.
4. **Verify every source loads.** Open each source where lessons will actually read it and confirm its full text is accessible (if using a private study notebook for 3+ lessons, load sources there too). Replace broken or paywalled links; tell the learner if one of their own links failed.
5. **Save `roadmap.md`.** Write the agreed plan, verified source list, and empty progress tracker.

## Output
One `roadmap.md` file per topic containing:
- **Goal:** concrete outcome the learner can perform or explain.
- **Known:** confirmed prior knowledge vs. `untested` areas.
- **Lessons:** one idea and `"After this you can..."` per lesson, tagged `Done`, `Now`, `Next`, or `Later`.
- **Sources:** verified URLs, optional notebook link, and any sources still pending load.
- **Progress:** blank section populated during lessons.

## Constraints
- **Approval before research:** never search or write files before the learner approves the roadmap.
- **Public sources only:** never load private notes, credentials, or sensitive personal files into third-party study notebooks.
- **No unverified links:** never save a source whose readable text was not confirmed.
- **Unavailable notebook:** mark sources as pending load, inform the learner, and continue with direct links.
