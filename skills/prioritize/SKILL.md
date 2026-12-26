---
name: "prioritize"
description: "Use when deciding what to work on today, ranking competing projects or tasks by what matters most, or evaluating whether to add one more thing to today's plan. Not for placing blocks on a calendar, recapping finished days, or drafting specs."
metadata:
  version: "1.0.0"
---

# /prioritize: competing projects -> ranked top 4 + waterline

## Goal
Trace competing projects and tasks back to your real why, recommend the highest-leverage top 4, and let you choose your picks and **waterline** (a cut line separating must-do picks above from optional work below).

## Input
Open projects, calendar commitments, or a typed list of candidates, plus your stated goals or priorities. If nothing provides any why at all, reply with one question asking what matters most right now and stop.

## Steps
1. **Check rest and energy first.** Respect active vacation or a day off (show no work picks). For today, check current energy (low -> suggest rest or a light day with one short block; moderate -> one priority pick; high -> full ranking). Never save or score energy answers.
2. **Handle "one more thing" separately.** When adding a new item to an already-chosen day, state clearly whether it beats an existing pick (and which item drops below the waterline) or should wait. Never append above the waterline without displacing something.
3. **Trace every candidate to an intrinsic why.** Keep asking "why does this matter?" until reaching an intrinsic goal, value, or person served — grounded only in stated goals, never invented. Mark missing links `why unclear`.
4. **Rank and cap at top 4.** Put already-committed priorities and fixed events first, then apply one question: *"If you could only advance one today, which leaves you closer to the why, counting what it unblocks?"* Favor work that changes something in the world over passive reading unless the learning unblocks a bigger change.
5. **Stress-test the closest call.** Pick one classic decision lens ([opportunity cost](https://en.wikipedia.org/wiki/Opportunity_cost), [cost of delay](https://en.wikipedia.org/wiki/Cost_of_delay), [theory of constraints](https://en.wikipedia.org/wiki/Theory_of_constraints), [critical path](https://en.wikipedia.org/wiki/Critical_path_method), [value of information](https://en.wikipedia.org/wiki/Value_of_information), [sunk cost](https://en.wikipedia.org/wiki/Sunk_cost), or [present bias](https://en.wikipedia.org/wiki/Present_bias)), argue for the runner-up, and swap if the why wins.
6. **Open only the top 4** and list up to 3 unblocked next actions each (mark drafts `SPEC FIRST`; name blockers). Present the ranked table, a dependency flowchart, at most one question on an unclear why, and ask for picks and the waterline.

## Output
1. Ranked table (at most 4 rows: project/event, traced why, up to 3 unblocked next actions) plus one line naming the decision lens used on the closest call.
2. Short dependency flowchart of what each pick unblocks.
3. One question on any unclear why (only if it could change the ranking) and a prompt for picks and waterline.

## Constraints
- **Read-only:** recommend only; never edit calendars, tasks, or goals.
- **Owner chooses:** never ask for picks before ranking, and never argue with the chosen waterline.
- **No fabricated tasks:** if a project has no unblocked action, state what blocks it.
