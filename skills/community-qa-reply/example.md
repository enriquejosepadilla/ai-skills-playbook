# Example: /community-qa-reply

![Doodle of what community-qa-reply does](doodle.png)

## When to reach for it
When you participate in a builder community or local forum and want an agent to draft helpful answers backed by things you actually built, without hallucinating or posting behind your back.

## Flow
```mermaid
flowchart LR
    A["Deduplicate incoming question ID"] --> B["Search proven shipped work only"]
    B --> C{"Proven match found?"}
    C -->|No| D["Stop: report no match"]
    C -->|Yes| E["Draft voice-matched reply; strip private links"]
    E --> F["Single preview: yes, instruction, or typed reply"]
    F --> G["Read thread, post once, re-read to confirm live"]
```

## Input
> **Thread:** `https://example.org/community/t/402` · **Channel:** `tools` · **Question ID:** `q-402` (no earlier record)
>
> **Question:** "Has anyone found a simple way to run ranked-choice voting for a small club without paying for a service?"
>
> **Project index:** `book-club/tally.py`, finished. A small Python script that counts ranked-choice votes from a CSV file. Proof: it counted our book club's 12 ballots in October 2026.
>
> **The owner's style:** short and friendly.
>
> **Later, the owner replies** "yes". The live reply is `https://example.org/community/t/402#reply-19`.

## Output

**Preview:**
- **Thread:** `https://example.org/community/t/402`
- **Proof (for you only, not in the reply):** `book-club/tally.py` counted 12 ballots in October 2026.
- **Draft:**
  > Yes! For our book club I wrote a small Python script that counts ranked-choice votes from a CSV file. We used it for 12 ballots in October.
- Reply `yes` to post it, or `skip`. You can also ask for a change or type your own reply.

**After "yes", posted once and read back:** `https://example.org/community/t/402#reply-19`

## It's working if
Community replies are genuinely helpful because they cite only real shipped work, never leak private workspace paths, and never double-post.
