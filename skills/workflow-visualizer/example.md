# Example: /workflow-visualizer

![Doodle of what workflow-visualizer does](doodle.png)

## When to reach for it
When an automated pipeline spans several scripts, schedules, and approvals and you want one source-backed diagram showing every failure path and missing skill.

## Flow
```mermaid
flowchart LR
    A["Read real workflow source files"] --> B["Extract cited steps, branches, waits, and skill tags"]
    B --> C["Build 1400px HTML/SVG lane diagram"]
    C --> D["Render 2x PNG + write source-trace notes"]
    D --> E["Run 5-point audit + inspect PNG at 700px"]
    E --> F{"All 5 checks pass?"}
    F -->|No| C
    F -->|Yes| G["Deliver PNG, HTML, and notes"]
```

## Input
> Draw our bakery's **wholesale invoicing** workflow. Save it in `exports/wholesale-invoicing/`.
> - `schedule.json` line 4: every Sunday at 6 p.m., start `draft_invoices.py`.
> - `draft_invoices.py` line 12: save the draft invoices.
> - `invoicing.md` line 8: the owner checks the drafts.
> - `invoicing.md` line 9: if approved, the `send-invoices` skill sends them.
> - `invoicing.md` line 10: if not approved, draft them again.

## Output
Saved in `exports/wholesale-invoicing/`:
- `wholesale-invoicing.png` (header: `2 no skill steps`)
- `wholesale-invoicing.html`
- `wholesale-invoicing-notes.md`:

| Box | Shape | Tag | Source |
| --- | --- | --- | --- |
| Sunday, 6 p.m. | Trigger | not a step | `schedule.json:4` |
| Draft invoices | Step | `no skill` | `draft_invoices.py:12` |
| Owner checks drafts | Decision | `no skill` | `invoicing.md:8` |
| Send invoices | Step | `skill: send-invoices` | `invoicing.md:9` |

Each arrow carries the tag of the step it leads to.

| Arrow | Label | Source |
| --- | --- | --- |
| Sunday, 6 p.m. -> Draft invoices | weekly start · `no skill` | `schedule.json:4` |
| Draft invoices -> Owner checks drafts | draft invoices · `no skill` | `invoicing.md:8` |
| Owner checks drafts -> Send invoices | approved · `skill: send-invoices` | `invoicing.md:9` |
| Owner checks drafts -> Draft invoices | not approved · `no skill` | `invoicing.md:10` |

**No skill (2):** Draft invoices, Owner checks drafts.

**Not documented:** what happens if the Sunday run or the sending fails.

**Audit: 5/5 passed**
1. All 4 arrows have a label and a tag.
2. All 4 boxes and 4 arrows have a source line.
3. No box is disconnected.
4. The header, diagram and notes all say 2 `no skill` steps.
5. The PNG is readable at 700 px wide.

## It's working if
Hidden manual handoffs, missing failure branches, and un-skilled steps jump off the page before an automation breaks in production.
