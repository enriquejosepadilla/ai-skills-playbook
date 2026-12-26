# Example: /period-recap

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
> "Recap Tuesday for our community book club prep."
> Planned: (1) Mail reminder to members, (2) Reserve library room, (3) Print 15 discussion sheets.
> Actuals: Reminder email sent; library booking confirmation on calendar; printing still unchecked. Bonus: picked up tea bags for the meeting.

## Output

| Planned | Status | Evidence |
| --- | --- | --- |
| Mail reminder to members | Done | Sent at 10:15 AM |
| Reserve library room | Done | Calendar confirmation: Room B, 7:00 PM |
| Print 15 discussion sheets | Open | Unchecked in task list |

**Diff**
- Finished both external-dependency tasks (reminder + room booking) on time.
- Added unscheduled prep: bought tea bags for the meeting.
- Printing slipped and still needs 10 minutes before Thursday.

**Proposed cleanup**
- **Close:** Mail reminder (sent 10:15 AM), Reserve library room (Room B confirmed).
- **Carry over:** Print 15 discussion sheets (move to tomorrow).

Did printing happen off-tracker, and is this okay to save and roll over? *(Optional: any one-line takeaway?)*

## It's working if
Closing a day takes under two minutes, completed tasks never linger open for weeks, and off days stay completely guilt-free.
