# Example: /kiss-it

![Doodle of what kiss-it does](doodle.png)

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
> **Book club reminder**
>
> Goal: Email members an RSVP link 24 hours before our monthly 7 p.m. meeting.
>
> Why: Members forget to RSVP, and the host runs out of chairs.
>
> Parts: (1) a database of members and meeting dates; (2) a program that checks the date every 5 minutes; (3) a web page for editing members; (4) the reminder email.

**Mode 2 (repeated failure):**
> Our reminder can't go out until it reads the dates in `meetings.csv`. Handwritten dates like "3rd Thu of Oct" have now failed the tests twice. Proposed fix: a 120-line parser that guesses what people meant.

## Output

**Mode 1**

**Goal:** Email members an RSVP link 24 hours before each monthly 7 p.m. meeting.

**Why:** Members forget to RSVP, and the host runs out of chairs.

| Part | Delete / Reuse / Simplify / Add | Why |
| --- | --- | --- |
| Database | Simplify | Two plain files, `members.csv` and `meetings.csv`, hold the same data. |
| Check every 5 minutes | Reuse | The computer's own scheduler can run one check a day at 7 p.m. |
| Web page for editing members | Delete | Not in the goal, and `members.csv` can be edited directly. |
| Reminder email | Add | It is the goal. |

**Simpler spec:** Every day at 7 p.m., the scheduler runs one script. If `meetings.csv` has a meeting tomorrow, the script emails everyone in `members.csv` the RSVP link.

**Mode 2**

**Call:** `simplify`

**Why:** Reading dates is a core blocker that failed twice, and a parser that guesses adds more to break.

**Next:** Drop the parser. Require dates like `2026-10-15` in `meetings.csv`, and stop with an error that names any row that doesn't match.

## It's working if
Specs shrink noticeably before anyone writes code, and bug fixes stop mutating into multi-layer retry and fallback machinery.
