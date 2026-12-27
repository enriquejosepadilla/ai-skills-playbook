# Example: /review

![Doodle of what review does](doodle.png)

## When to reach for it
When you want an honest, independent second pair of eyes on a draft plan, essay, or pull request before revising or shipping.

## Flow
```mermaid
flowchart LR
    A["Read work, goal, and lens"] --> B["Sort statements: Fact, Logic, Opinion"]
    B --> C["Test logic + lens dimensions unanchored"]
    C --> D["Group doubtful facts into one fact-check item"]
    D --> E["Rank top 10 findings high to low"]
    E --> F["Emit Verdict + strict Findings contract"]
```

## Input
> **Work (hiking club trip memo, lens: `plan/spec`):**
> "## Safety Plan
> Because every hiker brings a smartphone, nobody needs a paper trail map on the Pine Ridge loop. We will collect emergency phone numbers in a public spreadsheet so anyone can call for help. Our rescue response time is always under 20 minutes."

## Output
```markdown
# Review: reviewer-a

**Verdict:** needs a rethink: the safety plan relies on phone service and exposes private phone numbers.

## Findings

### F1: Smartphone premise does not guarantee navigation
- **Where:** Safety Plan
- **Type:** logic
- **Severity:** high
- **Problem:** Bringing a smartphone is necessary for phone maps, not sufficient for navigation on a ridge with dead batteries or no signal. The conclusion that paper maps are unneeded does not follow.
- **Fix:** Require at least one paper map per hike leader alongside offline phone maps.

### F2: Public emergency-contact sheet leaks personal data
- **Where:** Safety Plan
- **Type:** risk
- **Severity:** high
- **Problem:** Putting member phone numbers in a public spreadsheet exposes private contact details to anyone with the link and cannot be undone once scraped.
- **Fix:** Restrict emergency contacts to a private leader-only file deleted after the trip.

### F3: Unverified rescue response time claim
- **Where:** Safety Plan
- **Type:** fact-check
- **Severity:** medium
- **Problem:** "Our rescue response time is always under 20 minutes" is a factual claim stated as a certainty without evidence.
- **Fix:** Run verify on these.
```

## It's working if
Reviews surface sharp logic flaws and risks in seconds without turning into vague cheerleading, unsolicited rewrites, or invented fact-checks.
