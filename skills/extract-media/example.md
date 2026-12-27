# Example: /extract-media

![Doodle of what extract-media does](doodle.png)

## When to reach for it
When you need a clean, timestamped, local Markdown copy of a public talk, podcast episode, or essay to read carefully or feed into another skill.

## Flow
```mermaid
flowchart LR
    A["Check URL safety (public HTTP/S only)"] --> B["Route: YouTube, Podcast, or Article"]
    B --> C["Fetch captions, RSS cues, or main text"]
    C --> D{"Complete and verified?"}
    D -->|Yes| E["Save clean Markdown with status: complete"]
    D -->|No| F["Save with warning banner + status: incomplete; stop"]
```

## Input
> Extract `https://example.org/blog/sourdough-hydration-guide?utm_source=newsletter`

## Output

Saved: `exports/extract-media/2026-10-14-article-sourdough-hydration-guide.md` · `status: complete`

```markdown
---
source_url: "https://example.org/blog/sourdough-hydration-guide"
media_type: "article"
status: "complete"
incomplete_reason: null
title: "Choosing Hydration Ratios for Country Loaves"
author: "Community Baking Notes"
published_at: "2026-09-18"
duration_seconds: null
extracted_at: "2026-10-14T15:20:00Z"
extractor: "trafilatura"
---

Hydration measures water weight divided by total flour weight...
```

## It's working if
Paywalls, truncated transfers, and bot walls surface immediately as `incomplete` instead of silently feeding garbage into downstream summaries.
