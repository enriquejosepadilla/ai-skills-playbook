---
name: "workflow-visualizer"
description: "Use when building an accurate, source-cited diagram of a real workflow to inspect how steps connect and spot steps that lack a reusable skill. Not for playful illustrations, quick inline chat sketches, or UI mockups."
metadata:
  version: "1.0.0"
---

# /workflow-visualizer: workflow files -> audited PNG + source notes

## Goal
Turn real workflow definitions into a readable, complete PNG diagram where every box and arrow cites its source, every transition states what moves across it, and unautomated or un-skilled gaps stand out immediately.

*Acknowledgments:* General concepts (lane diagrams with labeled transitions, source tracing, gap audits, and pre-ship visual checks) inspired by [TheCraigHewitt/skills](https://github.com/TheCraigHewitt/skills) (MIT), [Are76/pulseport-portfolio-tracker](https://github.com/Are76/pulseport-portfolio-tracker), [Ruben-van-Breda/ai-skills-collection](https://github.com/Ruben-van-Breda/ai-skills-collection), and [geek-prateek/ai-coding-standards](https://github.com/geek-prateek/ai-coding-standards). Written in original wording.

## Input
The workflow name and its real source files (automation configs, scripts, skill docs, or design specs). Missing a source? Ask first and stop — never guess an undocumented step.

## Steps
1. **Inventory sourced facts.** Read every supplied source and list: trigger and schedule, inputs, ordered steps, decision branches, wait and failure paths, and outputs/recipients. Record the exact file and section/line for every box and arrow, and classify each step as `skill: <name>` or `no skill`.
2. **Generate self-contained HTML/SVG.** Lay out horizontal owner lanes on a light `1400` px wide canvas using distinct shapes: rounded pill for trigger/input, rectangle for step, diamond for decision, dashed amber/red box for wait or failure, and card for output or data store.
3. **Label every connection and highlight gaps.** Give every arrow a plain label naming what passes (or which branch fires) plus `skill: <name>` or `no skill`. Style every `no skill` step with a dashed border and warning badge, and display the total `no skill` count in the header.
4. **Render PNG and write source notes.** Render `<slug>.html` to `<slug>.png` at 2x scale using a headless browser. Write `<slug>-notes.md` with the complete box-and-arrow citation table, `no skill` gap list, any undocumented gaps, and check results.
5. **Run the five-point audit before shipping.** Fix misses and re-render until all five pass:
   - Every arrow names its payload/branch and `skill: <name>` or `no skill`.
   - Every box and arrow maps to a real source line in `<slug>-notes.md`.
   - Zero disconnected boxes (every non-start, non-terminal box has at least one arrow in and one out).
   - Header `no skill` count matches the diagram and notes file.
   - Inspect `<slug>.png` scaled down to `700` px wide: zero clipped, overlapping, or unreadable text.

## Output
Saved together in the chosen output directory:
- `<slug>.png` — high-resolution diagram
- `<slug>.html` — self-contained HTML/SVG source
- `<slug>-notes.md` — source citations, `no skill` audit, and five-point check results

## Constraints
- **Accuracy over decoration:** omit unsourced behavior and log unknowns in `<slug>-notes.md`.
- **Zero private data:** scrub real messages, personal names, secrets, phone/account numbers, and private ticket titles.
- **No regexes** in parsing or audit checks.
