# Example: /essay-draft

## When to reach for it
When you have a clear thesis and supporting points for a blog post or newsletter and want a tight draft that never fabricates your personal stories or jokes.

## Flow
```mermaid
flowchart LR
    A["Check Premise + Claims + Why"] --> B{"Premise and claims present?"}
    B -->|No| C["Stop: ask in 1 line"]
    B -->|Yes| D["Steelman opposing view; start in the middle"]
    D --> E["Leave [SLOT] markers for stories and humor"]
    E --> F["Confusion pass + open closing question"]
    F --> G["Return Draft, Ask Author, and Checklist"]
```

## Input
> **Premise:** Small neighborhood book clubs fall apart when they pick "important" books nobody actually wants to finish.
> **Claims:** (1) Guilt about unread chapters keeps members from showing up; (2) short, weird, or polarizing books spark better discussions than 600-page prestige picks.
> **Why:** I want our club to last five years instead of fizzling out after three months.

## Output

**1. Draft**
`[SLOT: one-sentence memory of the night half your club quietly skipped a 600-page classic]`

Nobody quits a book club because they hate reading. They quit because showing up empty-handed feels like failing a pop quiz.

The best defense of ambitious picks is real: stretching into harder books together is how many readers discover favorites they would never touch alone. We all want conversations that go deeper than small talk. The catch is that unread chapters kill attendance before the conversation starts. `[SLOT: a short, funny example of a weird 180-page book that sparked your loudest debate]`

If you had to rescue a fading book club tomorrow, which 200-page book would you assign — and which "classic" would you cut?

**2. Ask Author**
- Slot 1: Which specific long book caused your quietest turnout?
- Slot 2: What short or unusual pick sparked your best club debate?

**3. Checklist**
- Premise: arguable take (pass) · Unite: steelmanned ambitious picks (pass) · Confusion spots fixed: clarified why "failing a pop quiz" drives absences.

## It's working if
AI handles structure and clarity while your voice, stories, and wit stay 100% yours via `[SLOT]` prompts — never fabricated anecdotes.
