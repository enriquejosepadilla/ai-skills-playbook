# Example: /publish-checklist

![Doodle of what publish-checklist does](doodle.png)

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
> Publish our **autumn menu** post.
>
> **Approved:** 2026-10-12 · **Fact-check:** `PASS` · **Consent:** nobody is named or pictured · **Links:** none
> 1. **Blog** (`maplestreetbakery`, public, tested runbook). Title: "Fall Pastries Are Here". Text: "Pumpkin scones and apple tarts start Friday." Cover: `cover-v2.png`, cropped 16:9.
> 2. **Photo feed** (`maplestreetbakery`, public, no runbook). Caption, in the owner's words: "Fall is here, and so are the scones." Image: `square-v2.png`, cropped 1:1.
>
> **Later, the owner replies** "yes", then "posted" for the photo feed. The live posts are `https://example.org/blog/fall-pastries` and `https://example.org/photos/fall-pastries`.

## Output

**Preview:**
- **Blog** (`maplestreetbakery`, public)
  - Title: "Fall Pastries Are Here"
  - Text: "Pumpkin scones and apple tarts start Friday."
  - Cover: `cover-v2.png`, cropped 16:9 · Links: none
- **Photo feed** (`maplestreetbakery`, public), `Manual`: post this from your own account, then reply "posted".
  - Caption: "Fall is here, and so are the scones."
  - Image: `square-v2.png`, cropped 1:1 · Links: none
- **Privacy check:** nobody is named or pictured.

Publish this exact version and close once every channel is Live or Skipped?

**Receipt (after "yes" and "posted", with both posts checked live):**

| Channel | State | Live URL or Next Step |
| --- | --- | --- |
| Blog | Live | `https://example.org/blog/fall-pastries` |
| Photo feed | Live | `https://example.org/photos/fall-pastries` |

## It's working if
Publishing takes one clear yes instead of five scattered pings, placeholder text never goes live, and timeouts never create embarrassing duplicate posts.
