# Example: /browser-click

![Doodle of what browser-click does](doodle.png)

## When to reach for it
When an admin setting or board view has no API endpoint and an agent would otherwise tell you "open settings, click the gear icon, scroll down, and press Save."

## Flow
```mermaid
flowchart LR
    A["Check URL + task; enforce hard bans"] --> B{"Write or read-only?"}
    B -->|Write| C["Show exact preview; wait for explicit yes"]
    B -->|Read-only| D["Open tab + take interactive snapshot"]
    C --> D
    D --> E["Click by visible label; re-snapshot each step"]
    E --> F["Verify via API or screenshot; close temp tab"]
```

## Input
> "In our community garden's public event calendar admin page (`https://example.org/garden/calendar-settings`), turn on 'Show rain dates' and save the view."

## Output

**Preview (awaiting approval before clicking):**
- Page: `https://example.org/garden/calendar-settings`
- Change: Toggle `"Show rain dates"` from `Off` to `On`, then click `"Save view"` and confirm `"Save"`.
Approve this change?

*(After owner replies `yes`: agent opens tab -> snapshots interactive tree -> clicks `"Show rain dates"` by label -> re-snapshots -> clicks `"Save view"` -> re-snapshots confirmation dialog -> clicks `"Save"` -> reloads and captures screenshot confirming `"Show rain dates: On"` -> closes temporary tab.)*

**Done:** Enabled `"Show rain dates"` on `https://example.org/garden/calendar-settings`, confirmed persisted after reload via screenshot, and closed the temporary tab.

## It's working if
Agents stop punting browser chores back to you as click lists, never click stale buttons by accident, and always stop cold at login screens or financial pages.
