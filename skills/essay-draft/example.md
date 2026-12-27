# Example: /essay-draft

![Doodle of what essay-draft does](doodle.png)

## When to reach for it
When you have a clear thesis and supporting points for a blog post or newsletter and want a tight draft that never fabricates your personal stories or jokes.

## Flow
```mermaid
flowchart LR
    A["Check Premise + Claims + Why"] --> B{"Premise and claims present?"}
    B -->|No| C["Stop: ask in 1 line"]
    B -->|Yes| D["Give the other side its fair case; open on the tension"]
    D --> E["Leave [SLOT] markers for stories and humor"]
    E --> F["Confusion pass + open closing question"]
    F --> G["Return Draft, Ask Author, and Checklist"]
```

## Input
> **Premise:** Small book clubs fall apart when they pick "important" books, the 600-page prize winners nobody wants to finish.
>
> **Claims:** (1) Guilt about unread chapters keeps members home. (2) Short, odd books start better talks, because more people finish them.
>
> **Why:** I want our club to last. We all come for the talk.
>
> **The other side:** a hard book read together can take us further than we'd get alone.

## Output

**1. Draft**

Small book clubs fall apart when they pick "important" books, the 600-page prize winners nobody wants to finish.

There's a fair case for those books. A hard book read together can take us further than we'd get alone. And whichever books we like, we all come for the talk.

**Guilt keeps people home.** A member who hasn't read the chapters feels guilty about it, so they skip the night. `[SLOT: a night when an unread book kept people away]`

**Short, odd books start better talks.** More people finish them, so more people have something to say. `[SLOT: a short, odd book that got your club talking]`

Has a book nobody finished ever brought your club closer together?

**2. Ask Author**
- Slot 1: Which night did an unread book keep people away?
- Slot 2: Which short, odd book got your club talking?

**3. Checklist**
- **Premise:** arguable. A fan of long prize winners could disagree.
- **Unite check:** targets the habit of picking such books, not the people. Gives the fair case for hard books and names the shared ground.
- **Closing question:** open, and invites readers to test the claim against their own club.
- **Confusion spots:** one, fixed. "Important" could mean anything, so the first sentence says which books it means.

## It's working if
AI handles structure and clarity while your voice, stories, and wit stay 100% yours via `[SLOT]` prompts — never fabricated anecdotes.
