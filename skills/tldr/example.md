# Example: /tldr

## When to reach for it
When someone drops a 45-minute podcast or video link and you want the real takeaway in 10 seconds plus a saved transcript you can inspect if it is worth digging deeper.

## Flow
```mermaid
flowchart LR
    A["Verify exactly 1 public URL"] --> B["Run /extract-media to save full text"]
    B --> C{"Status complete and right page?"}
    C -->|No| D["Stop: explain what is missing + path"]
    C -->|Yes| E["Run /summarize (line 1 <=12 literal words)"]
    E --> F["Return summary + saved transcript path"]
```

## Input
> `/tldr https://example.org/videos/why-do-trail-runners-tape-heels`

## Output

**What** Pre-taping friction hotspots stops blisters before skin separates on long hikes.
**Why** Blisters form from repeated shear force inside damp socks; smooth low-friction tape absorbs that shear before fluid pockets develop.
**Example** Hikers who taped both heels at mile zero finished a 20-mile loop blister-free, while late taping after soreness failed.

```text
Friction + moisture -> skin shear -> blister
Tape at mile 0      -> tape takes shear -> intact skin
```

**For you (added)** Add pre-taping guidance to the Cedar Ridge Hiking Club gear checklist.
**Grain of salt** Based on small trail-club trials rather than clinical studies.

Full transcript: `exports/extract-media/2026-10-14-video-why-do-trail-runners-tape-heels.md`

## It's working if
Clickbait titles turn into one blunt 12-word answer, broken or paywalled links fail loudly instead of hallucinating, and the full transcript is always one click away.
