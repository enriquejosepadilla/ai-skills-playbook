---
name: "teach"
description: "Use when running or continuing a guided Socratic lesson on a topic that already has a saved roadmap. Not for creating a lesson roadmap, quick factual Q&A, summarizing one link, or making project decisions."
metadata:
  version: "1.0.0"
---

# /teach: topic roadmap -> one source-grounded Socratic lesson

## Goal
Close the learner's gaps on one roadmap idea using verified primary sources until they can explain it clearly in their own words.

## Input
- A saved `roadmap.md` file (including prior quiz results and lesson status). Missing a roadmap? State only that a lesson requires a roadmap first and stop — ask nothing and offer no plan.
- Optional path for saving the learner's takeaway (defaults to `roadmap.md`).

## Steps
1. **Load primary passages.** Read today's lesson sources directly from the roadmap (or study notebook). Open each cited passage and trust the primary text over any summary.
2. **Anchor and recall.** Show `Now`, `Next`, and today's `"After this you can..."` outcome. Re-ask one idea from last lesson (prioritize missed quiz items). Ask what the learner already knows about today's idea so you teach only the gaps.
3. **Teach with tight Socratic turns.**
   - Use a small inline visual to carry the facts; keep examples concrete and memorable.
   - Restate every fact needed to answer the question — never the answer itself.
   - Skip obvious questions; include at least one tricky edge case and put easily confused ideas side by side (what each is, when to use it).
   - Wrong or stuck? Hint with a fresh example; after two misses, explain plainly.
4. **Learner summary first.** Ask `"What did you learn?"` before giving any recap. Put corrections on a separate line.
5. **Quick transfer quiz.** Ask three brief questions on new examples (mix of multiple choice and short answer, including one edge case).
6. **Optional feedback.** Ask once: `"What worked, and what bored you?"`
7. **Fresh fact-check.** Have a fresh agent session audit only your teaching messages against the cited passages, listing every factual statement. Source, fix, or mark `"To check"` any failure, then report briefly how many held up. No fresh agent available? Audit yourself and say so.
8. **Update `roadmap.md`.** Advance lesson marks, record quiz results, corrections, verbatim takeaway, and verbatim feedback, and note which missed ideas return next time.

## Output
- Updated `roadmap.md` with status marks, quiz results, corrections, and verbatim learner takeaway and feedback.
- Short post-lesson fact-check note.

## Constraints
- **Short turns always:** every message (including closings) has at most 1 question, 2 sentences per paragraph, and 150 words total. Check and trim before sending.
- **Source discipline:** any unsourced fact requires finding and opening a public source (or marking `"To check"`). Always label made-up examples.
- **Respect the plan:** never alter the roadmap's goal or lesson list without asking.
