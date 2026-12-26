---
name: "period-recap"
description: "Use when closing out a finished day, week, or month to compare planned versus actual work, capture highlights, and clean up leftover tasks before rolling over. Not for formal project retrospectives, ranking tomorrow's priorities, or scheduling ahead."
metadata:
  version: "1.0.0"
---

# /period-recap: finished period -> diff, cleanup proposal & clean rollover

## Goal
Close a day, week, or month honestly without judgment so you capture what happened and roll into the next period clean.

## Input
A period (day, week, or month; default to yesterday in the morning or today in the evening), plus your plan file, calendar actuals, and completed tasks for that window. Unclear period? Ask once and stop.

## Steps
1. **Check for day off or low-energy day first.**
   - **Day off:** record the day-off note plus any optional bonus completed, roll over cleanly if eligible, reply briefly, and stop — no comparison table or cleanup.
   - **Low-energy or tough day:** kindness first; skip diffs, metrics, and leftover lists and let the recap wait.
2. **Gather actuals.** Read the period's planned items, actual calendar events, and completed tasks in the owner's local timezone. Flag any source that could not be reached instead of assuming zero activity.
3. **Compare Planned vs. Actual.** Show one compact table (planned vs. actual), any notable highlights recorded by the owner, and a 2 to 3 bullet **Diff** explaining what shifted or finished unexpectedly. Note any item inferred solely from the calendar.
4. **Propose task cleanup (if rolling over).** For every planned or active task from this period, propose one of two buckets:
   - **Close:** finished, with a one-line proof note.
   - **Carry over:** unfinished, with active-today tags cleared.
5. **Confirm before writing.** Ask the owner to confirm unticked items (checkboxes often lag real work), optionally share one highlight or takeaway, and approve the proposed closes and rollovers. Wait for explicit approval.
6. **Save and roll over after approval.** Record the confirmed summary and takeaway in the period's log file, apply only approved task updates, and advance the active-period file to the next day/week/month.

## Output
- **Before approval:** Planned vs. Actual table, 2–3 bullet Diff, proposed Close vs. Carry-over list, and confirmation prompt.
- **After approval:** saved period summary and clean rollover confirmation.

## Constraints
- **Never a grade:** report reality neutrally without lecturing, guilt, or streaks.
- **Approval gate:** save nothing, roll over nothing, and close zero tasks before explicit approval.
- **Read-only on calendar:** never alter historical calendar events.
- **Flag missing sources:** never treat an unreachable calendar or tracker as "nothing done".
