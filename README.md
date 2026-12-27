# AI skills playbook

34 skills you can read, copy and change. They are generic versions of the ones I built for my own AI bots, and the people and situations in the examples are made up. Some examples link to real tools and sources.

**What's a skill?** A page of instructions your AI opens when a task matches it. You explain a job well once, and you stop retyping the prompt.

**Who this is for:** you already get good results from AI, and now you want them to be reliable. On [Every's levels of AI adoption](https://every.to/p/where-do-you-fall-on-the-eight-levels-of-ai-adoption), that's level 5, Workflows.

![An idea goes through five steps: why, plan, build, check and learn. A failed check goes back to build.](images/path.png)

## This page moves fast

AI changes quickly, and I'm constantly learning. My skills change every couple of days, and they have slowly started to improve. Expect what you read here to change too.

![A sketch of two lines. Ideas stay above finished work. Finished work gets steeper until the gap between them stays the same.](images/gap.png)

I always have more ideas than I can finish. My goal is to keep that gap steady while I get faster at finishing.

## Lesson 1: catch a mistake

Start with [verify](skills/verify/SKILL.md). A new AI session that never saw the work being made checks it.

1. **Install it.** You need [Node](https://nodejs.org). Run this in your project folder, and pick your AI tool when it asks. Accept the defaults for the rest, and answer No if it offers `find-skills`:

   ```bash
   npx skills add enriquejosepadilla/ai-skills-playbook --skill verify
   ```

2. **Make something small with a mistake in it.** Ask your AI to save a list of 10 book titles with authors as `books.md`. Then open the file and delete one of the books.
3. **Write what "done" means.** For example: "The list has 10 books, and every book has its author."
4. **Run it.** In Claude Code, type `/verify books.md`, then paste your definition of done. In Codex, type `$verify books.md` instead.

**It worked if** the answer says `FAIL` and shows you the count. If it says `PASS`, check which evidence it says it opened, and run it again in a new chat.

## Lesson 2: connect the skills

Each skill does one job. The value comes from the order you run them in.

```mermaid
flowchart TD
    A["ideate<br/>why does it matter?"] --> B["what-am-i-missing<br/>does it exist already?"]
    B --> C["spec<br/>what does done mean?"]
    C --> D["kiss-it<br/>what can we cut?"]
    D --> E["build it"]
    E --> F["verify<br/>is it really done?"]
    F -->|FAIL| E
    F -->|PASS| G["retro<br/>what do we change next time?"]
```

Try it by hand with one small project. When you want to change a workflow, skill or automation, [change-delivery-pipeline](skills/change-delivery-pipeline/SKILL.md) runs a longer version, and stops for your approval before it builds. It needs two AI models and the skills listed in its Input section.

## Lesson 3: write your own

Pick a prompt you've typed more than twice. Every skill here has the same six parts:

| Part | The question it answers |
| :--- | :--- |
| **Header** | When should the AI use this, and when should it not? |
| **Goal** | What is the one job? |
| **Input** | What does it need, and what if that's missing? |
| **Steps** | What happens, in order? |
| **Output** | What exactly comes back? |
| **Constraints** | When does it stop, and what does it never do? |

1. **Download the playbook.** You need [Git](https://git-scm.com) and [Python 3](https://www.python.org):

   ```bash
   git clone https://github.com/enriquejosepadilla/ai-skills-playbook
   cd ai-skills-playbook
   ```

2. **Write the skill.** Copy the template below into `skills/<name>/SKILL.md` and fill it in. Remove the `<!-- -->` notes, and keep it under 500 words.

   <details>
   <summary><b>The skill template</b></summary>

   ````markdown
   ---
   name: "<name>"
   description: "Use when <concrete trigger or symptom>. Not for <closest adjacent request that must not trigger it>."
   metadata:
     version: "1.0.0"
   ---

   # /<name>: <what goes in> -> <what comes out>

   ## Goal
   <!-- One job, one sentence. -->

   ## Input
   <!-- Required inputs, any required companion skills or second model, and exact stop behavior when inputs are missing. -->

   ## Steps
   1. <concrete, verifiable step>

   ## Output
   <!-- Exact artifact or reply shape, required fields, and where it lands. -->

   ## Constraints
   <!-- Stop rules, hard safety boundaries, and what the skill never does. -->
   ````

   </details>

3. **Add an example.** Copy the second block of the [template file](skill-template.md) into `skills/<name>/example.md`, with a made-up input and the exact output you want.
4. **Check that no part is missing:**

   ```bash
   python3 schema/validate.py
   ```

The script compares your skill with the [schema](schema/skill.schema.json), the list of parts every skill needs. It can't tell you if the skill is any good. For that, copy its folder into your AI tool's skills folder (see [Before you install](#before-you-install)) and use it on real work.

## All 34 skills

Find the situation that matches yours. Each example has a workflow, an input and an output.

The doodles show what each skill does and which of my AI helpers has used it most. My face means I've used it, but none of my helpers has yet. A figure with no label means I don't have a clear answer yet.

### Decide what's worth doing

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/ideate/doodle.png' width='240' alt='Doodle of ideate'> | [ideate](skills/ideate/SKILL.md)<br>[example and workflow](skills/ideate/example.md) | You have an idea but haven't said why it matters |
| <img src='skills/what-am-i-missing/doodle.png' width='240' alt='Doodle of what-am-i-missing'> | [what-am-i-missing](skills/what-am-i-missing/SKILL.md)<br>[example and workflow](skills/what-am-i-missing/example.md) | You're about to build something that may already exist |
| <img src='skills/prioritize/doodle.png' width='240' alt='Doodle of prioritize'> | [prioritize](skills/prioritize/SKILL.md)<br>[example and workflow](skills/prioritize/example.md) | Everything feels important today |
| <img src='skills/break-it-down/doodle.png' width='240' alt='Doodle of break-it-down'> | [break-it-down](skills/break-it-down/SKILL.md)<br>[example and workflow](skills/break-it-down/example.md) | You have a pile of decisions and need one question at a time |

### Plan it

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/spec/doodle.png' width='240' alt='Doodle of spec'> | [spec](skills/spec/SKILL.md)<br>[example and workflow](skills/spec/example.md) | You know what and why, and need the how |
| <img src='skills/can-we-do-this-better/doodle.png' width='240' alt='Doodle of can-we-do-this-better'> | [can-we-do-this-better](skills/can-we-do-this-better/SKILL.md)<br>[example and workflow](skills/can-we-do-this-better/example.md) | You have a plan and want a smarter one before you build |
| <img src='skills/kiss-it/doodle.png' width='240' alt='Doodle of kiss-it'> | [kiss-it](skills/kiss-it/SKILL.md)<br>[example and workflow](skills/kiss-it/example.md) | A plan is getting complicated, or a fix keeps failing |

### Build it

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/spec-execution-loop/doodle.png' width='240' alt='Doodle of spec-execution-loop'> | [spec-execution-loop](skills/spec-execution-loop/SKILL.md)<br>[example and workflow](skills/spec-execution-loop/example.md) | A plan is approved and you want it built and checked without you |
| <img src='skills/change-delivery-pipeline/doodle.png' width='240' alt='Doodle of change-delivery-pipeline'> | [change-delivery-pipeline](skills/change-delivery-pipeline/SKILL.md)<br>[example and workflow](skills/change-delivery-pipeline/example.md) | You want to take a workflow, skill or automation from rough idea to a checked change |
| <img src='skills/multi-model-spin/doodle.png' width='240' alt='Doodle of multi-model-spin'> | [multi-model-spin](skills/multi-model-spin/SKILL.md)<br>[example and workflow](skills/multi-model-spin/example.md) | You want two or more AI models to work on the same problem and agree |
| <img src='skills/browser-click/doodle.png' width='240' alt='Doodle of browser-click'> | [browser-click](skills/browser-click/SKILL.md)<br>[example and workflow](skills/browser-click/example.md) | A job needs clicks on a web page |
| <img src='skills/file-layout/doodle.png' width='240' alt='Doodle of file-layout'> | [file-layout](skills/file-layout/SKILL.md)<br>[example and workflow](skills/file-layout/example.md) | You don't know where a file should go |

### Check it

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/verify/doodle.png' width='240' alt='Doodle of verify'> | [verify](skills/verify/SKILL.md)<br>[example and workflow](skills/verify/example.md) | AI says it's done and you want proof |
| <img src='skills/review/doodle.png' width='240' alt='Doodle of review'> | [review](skills/review/SKILL.md)<br>[example and workflow](skills/review/example.md) | You want to know what would make it better |
| <img src='skills/judge/doodle.png' width='240' alt='Doodle of judge'> | [judge](skills/judge/SKILL.md)<br>[example and workflow](skills/judge/example.md) | You need to know if a question is really yours to answer |
| <img src='skills/high-stakes-review/doodle.png' width='240' alt='Doodle of high-stakes-review'> | [high-stakes-review](skills/high-stakes-review/SKILL.md)<br>[example and workflow](skills/high-stakes-review/example.md) | An investor, lawyer or client will read it |

### Learn

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/lesson-plan/doodle.png' width='240' alt='Doodle of lesson-plan'> | [lesson-plan](skills/lesson-plan/SKILL.md)<br>[example and workflow](skills/lesson-plan/example.md) | You want a roadmap for a new topic |
| <img src='skills/teach/doodle.png' width='240' alt='Doodle of teach'> | [teach](skills/teach/SKILL.md)<br>[example and workflow](skills/teach/example.md) | You have a roadmap and want a tutor that asks questions |
| <img src='skills/extract-media/doodle.png' width='240' alt='Doodle of extract-media'> | [extract-media](skills/extract-media/SKILL.md)<br>[example and workflow](skills/extract-media/example.md) | You need the full text of a video, article or podcast |
| <img src='skills/summarize/doodle.png' width='240' alt='Doodle of summarize'> | [summarize](skills/summarize/SKILL.md)<br>[example and workflow](skills/summarize/example.md) | You need a long text in under 100 words |
| <img src='skills/tldr/doodle.png' width='240' alt='Doodle of tldr'> | [tldr](skills/tldr/SKILL.md)<br>[example and workflow](skills/tldr/example.md) | You have one link and want the point |
| <img src='skills/personal-glossary/doodle.png' width='240' alt='Doodle of personal-glossary'> | [personal-glossary](skills/personal-glossary/SKILL.md)<br>[example and workflow](skills/personal-glossary/example.md) | You want to keep an idea in your own words |
| <img src='skills/chat-history-import/doodle.png' width='240' alt='Doodle of chat-history-import'> | [chat-history-import](skills/chat-history-import/SKILL.md)<br>[example and workflow](skills/chat-history-import/example.md) | You want to keep what's in your old AI chats |

### Write and share

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/writing-style-profile/doodle.png' width='240' alt='Doodle of writing-style-profile'> | [writing-style-profile](skills/writing-style-profile/SKILL.md)<br>[example and workflow](skills/writing-style-profile/example.md) | AI drafts don't sound like you |
| <img src='skills/essay-draft/doodle.png' width='240' alt='Doodle of essay-draft'> | [essay-draft](skills/essay-draft/SKILL.md)<br>[example and workflow](skills/essay-draft/example.md) | You have a point to make and want help shaping it |
| <img src='skills/community-qa-reply/doodle.png' width='240' alt='Doodle of community-qa-reply'> | [community-qa-reply](skills/community-qa-reply/SKILL.md)<br>[example and workflow](skills/community-qa-reply/example.md) | Someone in a community asks about something you've built |
| <img src='skills/publish-checklist/doodle.png' width='240' alt='Doodle of publish-checklist'> | [publish-checklist](skills/publish-checklist/SKILL.md)<br>[example and workflow](skills/publish-checklist/example.md) | A finished piece is going out on one or more channels |

### Run your day

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/daily-plan/doodle.png' width='240' alt='Doodle of daily-plan'> | [daily-plan](skills/daily-plan/SKILL.md)<br>[example and workflow](skills/daily-plan/example.md) | You know your priorities and need them on a calendar |
| <img src='skills/period-recap/doodle.png' width='240' alt='Doodle of period-recap'> | [period-recap](skills/period-recap/SKILL.md)<br>[example and workflow](skills/period-recap/example.md) | A day, week or month just ended |
| <img src='skills/reflective-check-in/doodle.png' width='240' alt='Doodle of reflective-check-in'> | [reflective-check-in](skills/reflective-check-in/SKILL.md)<br>[example and workflow](skills/reflective-check-in/example.md) | You want a private place to say how you feel |

### Improve the system

| | Skill | Use it when |
| :--- | :--- | :--- |
| <img src='skills/retro/doodle.png' width='240' alt='Doodle of retro'> | [retro](skills/retro/SKILL.md)<br>[example and workflow](skills/retro/example.md) | A project just finished |
| <img src='skills/ux-metrics/doodle.png' width='240' alt='Doodle of ux-metrics'> | [ux-metrics](skills/ux-metrics/SKILL.md)<br>[example and workflow](skills/ux-metrics/example.md) | You need to decide how to measure if a workflow is helping |
| <img src='skills/workflow-visualizer/doodle.png' width='240' alt='Doodle of workflow-visualizer'> | [workflow-visualizer](skills/workflow-visualizer/SKILL.md)<br>[example and workflow](skills/workflow-visualizer/example.md) | You want to see how a workflow really runs, and where it has gaps |
| <img src='skills/failure-threshold-alert/doodle.png' width='240' alt='Doodle of failure-threshold-alert'> | [failure-threshold-alert](skills/failure-threshold-alert/SKILL.md)<br>[example and workflow](skills/failure-threshold-alert/example.md) | An automation keeps losing its connection or sign-in, and nobody notices |

## Before you install

- **Read a skill first.** It's one page, and your AI will follow it.
- **Install what you'll use.** Start with one, not 34.
- **Some skills call others.** Their Input section lists what else they need.
- **To see them all in your terminal:** `npx skills add enriquejosepadilla/ai-skills-playbook --list`
- **To install by hand:** copy a skill's folder into `~/.claude/skills/` for Claude Code, or `~/.agents/skills/` for Codex.

## License

[MIT](LICENSE). You can copy, change and share these skills. Keep the license note with them. The license doesn't cover my photo.
