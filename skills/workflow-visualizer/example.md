# Example: /workflow-visualizer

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
> Visualize our bakery's **Weekly Wholesale Invoicing** workflow from `schedules.json` (runs Sundays 6 p.m.), `scripts/build_invoices.py`, and `docs/invoicing-sop.md` (owner approves email preview before sending).

## Output
Generated in `exports/wholesale-invoicing/`:
- `wholesale-invoicing.html` & `wholesale-invoicing.png` (header badge: `1 no-skill step`, checked clean at 700 px wide)
- `wholesale-invoicing-notes.md`:

| Element | Kind | Skill / Gap | Source |
| --- | --- | --- | --- |
| Sunday 6 p.m. schedule | Trigger | `no skill` | `schedules.json:L4` |
| Generate draft PDFs | Step | `build_invoices.py` | `scripts/build_invoices.py:L12` |
| Owner preview gate | Wait | `publish-checklist` | `docs/invoicing-sop.md:L18` |
| Send approved invoices | Output | `publish-checklist` | `docs/invoicing-sop.md:L24` |

**Audit:** 5/5 checks passed (all arrows labeled, all nodes cited, 0 orphans, 1 `no skill` step matched, legible at 700 px).

## It's working if
Hidden manual handoffs, missing failure branches, and un-skilled steps jump off the page before an automation breaks in production.
