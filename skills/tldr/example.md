# Example: /tldr

![Doodle of what tldr does](doodle.png)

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
> `/tldr https://example.org/blog/tape-your-heels` · **Save in:** `exports/` · **Today:** 2026-10-14
>
> **What `/extract-media` saves (`status: complete`):** an article saying that damp socks rub the skin until it blisters, and that tape takes the rubbing instead. The author taped both heels before one 20-mile hike and got no blisters. It ends: "Tape your heels before you start, not once they hurt."

## Output

**What** Tape your heels before a hike, not once they hurt.

**Why** Damp socks rub skin until it blisters; tape takes the rubbing instead.

**Example** The author taped both heels before a 20-mile hike and got no blisters.

```text
No tape: sock rubs skin -> blister
Tape:    sock rubs tape -> no blister
```

**For you (added)** No project context.

**Grain of salt** Based on one hike by one person.

Full transcript: `exports/2026-10-14-article-tape-your-heels.md`

## It's working if
Clickbait titles turn into one blunt 12-word answer, broken or paywalled links fail loudly instead of hallucinating, and the full transcript is always one click away.
