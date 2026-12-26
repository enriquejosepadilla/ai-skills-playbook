# Example: /kiss-it

## When to reach for it
When a draft spec looks heavier than the problem, or when a fix fails twice and you feel tempted to add another guard or retry layer.

## Flow
```mermaid
flowchart LR
    A["Spec or repeated failure"] --> B{"Spec or failure?"}
    B -->|Spec| C["Test each part: Delete, Reuse, Simplify, Add"]
    C --> D["Emit cut list and simpler spec"]
    B -->|Failure| E{"Failed twice?"}
    E -->|Edge case| F["Stop: clear error and list edge case"]
    E -->|Core blocker| G["Stop patching: redesign simpler"]
```

## Input

**Mode 1 (spec before building):**
> **Book Club RSVP Reminder Bot**
> Goal: Email members 24 hours before our monthly neighborhood book club meeting.
> Why: Members forget to RSVP and the host runs out of chairs.
> Parts: (1) SQLite database for members, receipts, and retry queues; (2) 5-minute polling daemon; (3) admin web dashboard; (4) plain-text reminder email 24 hours before the meeting with an RSVP link.

**Mode 2 (repeated failure):**
> Our date parser failed tests twice on handwritten dates like `"3rd Thu of Oct"` in `meetings.csv`. Proposed 3rd fix: a 120-line natural-language parser with fallback heuristics.

## Output

**Mode 1**

**Goal:** Email book club members 24 hours before each monthly meeting with an RSVP link.
**Why:** Prevent forgotten RSVPs so the host knows how many chairs to set up.

| Part | Delete / Reuse / Simplify / Add | Why |
| --- | --- | --- |
| SQLite database + retry queue | Simplify | A plain CSV of members and meeting dates in git covers 20 members with zero schema upkeep. |
| 5-minute polling daemon | Reuse | One daily scheduled script checks tomorrow's date with no always-on process. |
| Admin web dashboard | Delete | Editing `members.csv` directly meets the goal without building a UI. |
| Reminder email 24 hours before meeting | Add | Core stated requirement. |

**Simpler spec:** Keep `members.csv` and `meetings.csv` in git. Run one daily scheduled script that checks whether a meeting is tomorrow and sends one plain-text reminder email with the RSVP link.

**Mode 2**

**Call:** `simplify`
**Why:** Two failures on a core parser mean adding heuristics piles up brittle machinery instead of removing the failure class.
**Next:** Require ISO `YYYY-MM-DD` dates in `meetings.csv`, parse with `datetime.date.fromisoformat`, and exit with a clear error naming any bad row.

## It's working if
Specs shrink noticeably before anyone writes code, and bug fixes stop mutating into multi-layer retry and fallback machinery.
