# Example: /community-qa-reply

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
> **Thread:** `https://example.org/community/t/402` · **Question ID:** `q-402`
> **Question:** "Has anyone found a simple way to run ranked-choice voting for a small club without paying for SaaS?"

## Output

**Preview (awaiting owner reply):**
- **Thread:** `https://example.org/community/t/402`
- **Proven source (internal only — stripped from draft):** `book-club/tally.py` (used on 12 ballots, Oct 2026).
- **Exact draft:**
  > We hit the exact same thing in our neighborhood book club! We exported our free poll form to CSV and ran a tiny 50-line stdlib Python instant-runoff script that prints each elimination round and handles ties without guessing. Happy to share the snippet if helpful.
- Reply `yes` to post, `skip`, an edit instruction, or your own replacement reply.

*(Owner replies `yes` -> agent reads thread (not yet posted) -> posts once -> re-reads thread to verify exact text -> returns live link `https://example.org/community/t/402#reply-19`.)*

## It's working if
Community replies are genuinely helpful because they cite only real shipped work, never leak private workspace paths, and never double-post.
