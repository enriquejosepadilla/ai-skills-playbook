# Example: /multi-model-spin

![Doodle of what multi-model-spin does](doodle.png)

## When to reach for it
When an architecture choice, tricky essay angle, or visual layout is important enough that one model's blind spot could cost you hours.

## Flow
```mermaid
flowchart LR
    A["Write shared brief"] --> B["Run 2+ models isolated in parallel"]
    B --> C{"Visual taste or text/code?"}
    C -->|Visual| D["Owner picks base by looking; driver merges"]
    C -->|Text/Code| E["Round 1: cross-critique and vote"]
    E --> F{"Single winner?"}
    F -->|Tie| G["Neutral tie table for owner"]
    F -->|Yes| H["Winner writes final; Round 2 agreement check"]
```

## Input
> Spin 3 models (Model A, Model B, Model C) on: "Design the simplest offline-first check-in flow for our 80-person weekend trail race where cell service is dead at the finish line."

## Output
**Runs:** Model A, Model B, Model C (all completed).

**Result (`final.md` — Model B chosen 2–1 as base):**
- Assign every runner a 3-digit bib number and pre-load a static CSV onto two tablets.
- Volunteers tap bib numbers into an offline local web form that appends timestamped rows to browser local storage and downloads a backup CSV every 15 minutes.
- At the end of the race, merge both backup CSVs by bib number and resolve any duplicate timestamp manually.
- *Borrowed from Model A:* paper clipboard backup sheet for the first 20 finishers in case a tablet battery dies.
- *Borrowed from Model C:* color-coded finish-line chute by distance (5K vs. 10K) so bib entry never mixes divisions.

**Disagreement left:** Model C preferred QR wrist tags over typed bib numbers; Model A and Model B noted wet mud smears paper QR codes on trail runs.

## It's working if
One model's weak spot gets caught in Round 1, and you receive one blended answer instead of three competing essays to merge by hand.
