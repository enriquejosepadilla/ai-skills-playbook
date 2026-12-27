# Example: /chat-history-import

![Doodle of what chat-history-import does](doodle.png)

## When to reach for it
When you export months of old AI chats or notes and want the handful of lasting ideas indexed cleanly without dumping 400 noisy transcripts into your daily workspace.

## Flow
```mermaid
flowchart LR
    A["Inspect export: counts, dates, skips"] --> B["Wait for go; normalize records"]
    B --> C["Run 20-item pilot + quote & secret scans"]
    C --> D{"Pilot approved?"}
    D -->|No| E["Adjust filters and re-run pilot"]
    D -->|Yes| F["Import 1 month per commit; keep core bio untouched"]
```

## Input
> "Import `exports/assistant-2026.zip` into `private-vault/` (raw) and `notes/history/` (one-line headlines)."

## Output

**Step 1 Inspection (paused for go):**
- Found **184 conversations** spanning `2026-01-04` to `2026-09-30` (JSON format).
- Skipping 42 embedded images and 3 PDF attachments by default.
- Ready to run a 20-chat pilot from January 2026 first — proceed?

*(After pilot approval and monthly batch runs:)*

**Final Summary:**
- **Imported:** 31 headlines across 9 monthly commits; 148 routine chats skipped; 5 withheld (confidential work / sensitive private details).
- **Example headline (`notes/history/2026-03.md`):**
  `- Lesson: "Baking smaller mid-week batches cut waste faster than a loyalty promo" -> [2026-03-14-bakery-waste.md](private-vault/2026/03/2026-03-14-bakery-waste.md)`
- **Safety scans:** 0 unresolved hits (1 false positive reviewed and logged). Core profile untouched.

## It's working if
80%+ of noisy chat history gets filtered out, every saved headline traces back to an exact quote you actually wrote, and zero secrets survive into git.
