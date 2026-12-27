# Example: /reflective-check-in

![Doodle of what reflective-check-in does](doodle.png)

## When to reach for it
At the end of a heavy or scattered day when you want to get feelings out of your head and saved cleanly without being graded, coached, or nagged about streaks.

## Flow
```mermaid
flowchart LR
    A["Receive words in private chat"] --> B{"Off the record / safety check?"}
    B -->|Off the record| C["Listen warmly; save nothing"]
    B -->|Save enabled| D["Organize touched groups without advising"]
    D --> E["Anonymize other names; strip secrets"]
    E --> F["Append to daily file and read back"]
    F --> G["Reply warmly + at most one gentle question"]
```

## Input
> **Journal:** `journal/` (private) · **Now:** 2026-10-14 20:15
>
> "I'm wiped out. My shoulders are sore from hauling mulch at the community garden, and I snapped at my friend Sam over the shed keys. We were both rushing to beat the rain. I still feel bad about my tone."

## Output

That sounds like a hard day. I saved this to `journal/2026/10/2026-10-14.md` and read it back to check:

```markdown
## 2026-10-14 20:15
- **Feeling:** "wiped out"
- **Weighing on me:** "I snapped at my [friend] over the shed keys"
- **Body:** sore shoulders from hauling mulch at the community garden
- **Head:** "We were both rushing to beat the rain"
- **Heart:** "I still feel bad about my tone"
```

What's sitting with you most right now?

## It's working if
Notes stay private and low-pressure, other people's details are anonymized automatically, and transient write errors never drop an entry.
