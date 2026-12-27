# Example: /failure-threshold-alert

![Doodle of what failure-threshold-alert does](doodle.png)

## When to reach for it
In scheduled agent jobs that depend on external APIs or connectors, so transient blips stay quiet while real broken credentials alert you exactly once.

## Flow
```mermaid
flowchart LR
    A{"Run succeeded?"} -->|Yes| B["Reset count to 0; stop"]
    A -->|No| C{"Connection or auth failure?"}
    C -->|No| D["Ignore missed run or logic bug; stop"]
    C -->|Yes| E["Sanitize error; save count + 1"]
    E --> F{"Hit threshold N once?"}
    F -->|Yes| G["Send one sanitized alert; mark alerted"]
    F -->|No| H["Stop quietly without alerting"]
```

## Input
> **Automation:** `bakery-order-sync` · **Threshold:** 3 · **Current state:** `count=2, first=2026-10-12 06:00, alerted=no`
> **Run result (2026-10-12 08:00):** Failed — `HTTP 401 Unauthorized calling orders API with Bearer EXAMPLE-TEST-TOKEN; token expired.`

## Output

**Local state updated (`state/connection-failures.md`):**
```markdown
- **bakery-order-sync:** count=3 · first=2026-10-12 06:00 · latest=2026-10-12 08:00 · alerted=yes · last_error=HTTP 401 Unauthorized calling orders API with Bearer [redacted]; token expired.
```

**Operator alert sent (once):**
> **Subject:** Connection failing: bakery-order-sync
> **Body:** `bakery-order-sync` failed 3 runs in a row reaching the orders API (first: 2026-10-12 06:00, latest: 2026-10-12 08:00). Last error: `HTTP 401 Unauthorized calling orders API with Bearer [redacted]; token expired.`

## It's working if
One-off network hiccups never wake you up, expired tokens trigger a single clean alert on failure #3, and no secret ever appears in logs or alerts.
