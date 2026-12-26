---
name: "ideate"
description: "Use when starting an idea or task whose why is not settled yet, before writing a spec or exploring solutions. Not for settled What + Why ready for a spec, pure factual Q&A, or quick-parking a rough note."
metadata:
  version: "1.0.0"
---

# /ideate: rough idea -> confirmed why summary

## Goal
Settle and record why an idea matters before exploring any options, designs, or implementation details.

## Input
A rough idea or request, plus any existing project list, active top priorities, or related tasks. Missing the idea? Ask in one sentence and stop.

## Steps
1. **Check existing context first.** Silently read your current priority list and open tasks for overlap or conflict. Never ask what you can read, and never let existing notes replace asking why.
2. **Apply the focus guardrail.** If you have active top-priority goals and this idea does not serve them, pause before asking why. Name the active priorities and ask whether to continue now or park the idea as a draft. If parked, stop.
3. **Ask open why questions.** Ask 1 to 2 crisp open questions, one per turn, building on each answer. Give no leading examples or multiple-choice options. Count reasons already volunteered, but always ask at least one probing question. Use up to 4 questions only for tangled motives or high-stakes, irreversible, or public work.
4. **Split independent whys.** Answers that explain each other deepen one why. If two independent whys emerge, ask which one to pursue now and park the other as a separate draft.
5. **Draft a one-line inversion.** Write one line stating what would make you regret doing this and what signal would change your mind. Ask no extra question for it.
6. **Confirm verbatim.** Show the one-sentence why in the owner's exact words alongside the inversion. Wait for explicit confirmation before finalizing. On correction, revisit step 3.

## Output
Once confirmed, emit a compact **Why Summary**:
```markdown
## Why Summary
- **What:** <1 line>
- **Why:** <1 sentence, owner's confirmed words>
- **Why Chain:** *(the sequence of why questions and answers)*
  1. <Q&A step>
  2. <Q&A step>
- **Stakes:** small/private/reversible | public/irreversible/high-stakes
- **Inversion (why-risk):** We would regret this if <1 line> — change mind if <1 line>.
- **Parked Whys:** <separate draft(s), or none>
```

## Constraints
- **Why only, never how:** exclude options, designs, tools, recommendations, and spec drafting.
- **Verbatim why:** never reword a confirmed why sentence.
- **One thread, one why:** never bundle two unrelated motives into one task.
- **No leading prompts:** never suggest answers or options during the why-dig.
