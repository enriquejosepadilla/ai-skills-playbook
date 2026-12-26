---
name: "daily-plan"
description: "Use when turning confirmed priorities into a realistic time-blocked schedule for today or a named day, checking what is on today, or replanning mid-day. Not for ranking competing projects, formal retrospectives, or modifying shared events without approval."
metadata:
  version: "1.0.0"
---

# /daily-plan: confirmed priorities + calendar -> approved time-blocked day

## Goal
Place your confirmed priorities onto today's calendar realistically while protecting rest, essentials, and work-hour boundaries.

## Input
Current local time, today's calendar, confirmed picks with a **waterline** (cut line: committed above, optional below), and defaults (essentials like meals and movement, daily work cap, evening cutoff). Project blocks and work meetings count toward the cap; meals, movement, and breaks do not. No picks yet? Pause and rank priorities first.

## Steps
1. **Check rest, vacation, and energy first.**
   - **Day off or vacation:** acknowledge it, schedule no work, and stop (unless one small bonus block is requested).
   - **Low energy:** offer a light day (one short block, essentials protected, rest open).
   - **Calendar unreachable:** warn in one line and ask before scheduling.
2. **Plan from right now, not a stale morning plan.**
   - Only asked "what is on today?" Show the current `Time | What` table with conflicts and stop.
   - Already planned and nothing shifted? Show the schedule and stop.
3. **Fit blocks only into remaining open time.** Never cross the evening cutoff or work cap — list overflow under "Does not fit." Place in order:
   1. Essentials (meals, movement, travel/prep buffers, timed errands — skip past ones).
   2. Confirmed picks above the waterline, in rank order (one block per project).
   3. Leftover work capacity goes to the top pick.
   Overlap only non-competing activities (for example, audio briefings during light chores — never focus work or active meetings).
4. **Show one preview table and wait for approval.** Flag only real issues (clashes, missing travel time, overload past cap, unscheduled top pick). Present one `Time | What` table with new blocks marked `NEW` and an explicit "Does not fit" list. Wait for explicit approval before editing the calendar.
5. **Apply and support safe replanning.** After approval, write project-titled calendar blocks whose descriptions list the ordered tasks. On mid-day replanning, adjust only remaining unstarted self-owned blocks and show a preview first. Always ask before changing any event with other attendees.

## Output
Compact preview (under 250 words): brief conflict/overload flags, one `Time | What` table marking new or moved blocks, and what does not fit — followed by applied calendar changes only after approval.

## Constraints
- **Approval gate:** never modify a calendar before explicit confirmation (or an explicit single-block move command on a private solo block).
- **Never touch shared invites silently:** always ask before moving or editing multi-attendee events.
- **No guilt or cramming:** overflow is listed plainly, never squeezed past boundaries.
