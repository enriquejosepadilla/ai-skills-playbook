# Example: /period-recap

![Doodle of what period-recap does](doodle.png)

## When to reach for it
At the end of a workday or week to reconcile what actually got done, close finished tasks, and start tomorrow without stale leftovers.

## Flow
```mermaid
flowchart LR
    A["Pick period and check day-off / low energy"] --> B{"Normal recap?"}
    B -->|Off or low| C["Stop kindly: log day off or defer recap"]
    B -->|Yes| D["Gather planned vs. calendar and task actuals"]
    D --> E["Show compact Diff + Close vs. Carry-over list"]
    E --> F["Wait for approval, then save and roll over"]
```

## Input
> "Recap Tuesday for our book club prep. It was a normal day."
>
> **Planned:** (1) mail the reminder, (2) reserve the library room, (3) print 15 discussion sheets.
>
> **Task list:** the reminder is ticked. The room and the printing are not.
>
> **Calendar:** "Library room booked."
>
> **Tuesday's note:** "Also bought tea for the meeting."

## Output

| Planned | Actual |
| --- | --- |
| Mail the reminder | Done (ticked) |
| Reserve the library room | Looks done (from the calendar only) |
| Print 15 discussion sheets | Not ticked |

**Highlight:** you also bought tea for the meeting.

**Diff**
- The reminder went out, and the room looks booked.
- The printing is still open.
- The tea wasn't planned.

**Proposed cleanup**
- **Close:** mail the reminder (ticked in the task list); reserve the library room (booking is on the calendar).
- **Carry over:** print 15 discussion sheets, with the "today" tag cleared.

Is the room really booked, and did the printing happen? If you like, add one takeaway. Then say yes and I'll save this and roll over; nothing changes before that.

## It's working if
Closing a day takes under two minutes, completed tasks never linger open for weeks, and off days stay completely guilt-free.
