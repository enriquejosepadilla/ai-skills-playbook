# Example: /publish-checklist

## When to reach for it
When a finished newsletter essay, photo post, or announcement needs to go out to two or three public platforms and you want one clean approval check and zero double-posts.

## Flow
```mermaid
flowchart LR
    A["Audit handoff files, approvals, and privacy"] --> B{"Handoff complete?"}
    B -->|No| C["Stop: return 1 fix list to creator"]
    B -->|Yes| D["Show 1 consolidated exact preview; wait for yes"]
    D --> E["Post once per channel (check live before retry)"]
    E --> F["Verify every live URL; emit receipt"]
```

## Input
> Publish Maple Street Bakery's **Autumn Menu Announcement** (`final-v2.md`, `cover.png`, approved 2026-10-12, fact-check `PASS`) to: (1) Blog newsletter (automated), (2) Photo feed (manual — owner posts from phone).

## Output

**Preview (awaiting single yes):**
- **Blog newsletter** (`@maplestreetbakery`, public): exact title `"Fall Pastries Are Here"`, exact body from `final-v2.md`, cover `cover.png` (16:9 crop checked), link `https://example.org/fall-menu`.
- **Photo feed** (`Manual`): exact 2-line caption + `cover-square.png` ready for phone upload.
- **Privacy check:** zero customer names, zero private addresses, zero placeholder tokens.
Publish this exact version and close once both channels are Live or Skipped?

*(After owner approves -> blog posted once & verified live -> owner replies "posted" for photo feed -> verified live:)*

| Channel | State | Live URL / Next Step |
| --- | --- | --- |
| Blog newsletter | Live | `https://example.org/blog/fall-pastries` |
| Photo feed | Live | `https://example.org/photos/fall-pastries` |

## It's working if
Publishing takes one clear yes instead of five scattered pings, placeholder text never goes live, and timeouts never create embarrassing duplicate posts.
