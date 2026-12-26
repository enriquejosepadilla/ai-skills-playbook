---
name: "multi-model-spin"
description: "Use when you want two or more independent AI models or sessions to tackle the same question, plan, draft, code change, or visual in parallel, critique each other, and converge on one answer. Not for single-model tasks, minor tweaks to an existing graphic, or quick inline sketches."
metadata:
  version: "1.0.0"
---

# /multi-model-spin: one brief -> one consensus answer

## Goal
Run multiple independent model sessions on the same brief so they cross-critique without anchoring and produce one stronger result.

## Input
A work brief (goal, why, files to read, and done criteria) plus a line-up of at least two runs (for example: three different models, or two copies each of two models). Missing the work or fewer than two runs? Ask or stop; a spin requires at least two.

## Steps
1. **Write one shared brief.** Save a self-contained `brief.md` in a working folder: the request, the why, exact input files, and what done looks like.
2. **Launch isolated parallel runs.** Start every run in its own fresh session with the brief plus: "Work alone; do not read other answers. Save yours to `<folder>/<label>.md`. Describe file edits instead of applying them." Wait until all finish.
3. **Choose mode: text/code vs. visual/taste.**
   - **Visual/taste mode:** Show all rendered images side by side with neutral labels and zero scores or recommendations. Ask one question: "Which one is the base?" The chosen run merges requested elements from the others into `final.png` and handles any follow-up tweaks as versioned files. If none work, add feedback to the brief and retry once, then stop.
   - **Text/code mode (Steps 4–6):**
4. **Round 1 — blind cross-critique.** Send every run the other answers and ask each to append: the strongest base (its own counts), what to borrow from the rest, and what is wrong in any answer.
5. **Pick one writer.** Count picks per answer. The top pick alone writes `final.md` (or applies file changes) using everyone's notes. On a tie, stop and show the owner a neutral table (`Tied answer | Picked by | Reasoning | Risks`) with no recommendation; their choice becomes the writer.
6. **Round 2 — agreement check.** Have the other runs inspect the final result and reply `agree` or name the one change they still want and why. The writer applies what it accepts, then stop.

## Output
The converged result (summary plus link if long), which models ran (noting any skipped or failed run), and one line on any remaining disagreement (or `All agreed.`).

## Constraints
- **Facilitator only:** pass messages and count picks; never inject your own answer or break ties yourself.
- **One writer at a time:** never let parallel runs edit shared files simultaneously.
- **Human escalation only on why or ties:** keep implementation disagreements among the models; escalate only a tie or a conflict over the owner's why.
- **Safety:** parallel runs never send, publish, delete, or touch accounts without explicit owner approval.
