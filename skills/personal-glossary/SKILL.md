---
name: "personal-glossary"
description: "Use when someone defines an idea or concept in their own words and wants to log it in a personal glossary anchored to a verified Wikipedia source. Not for general web research, book summaries, or saving private notes about people."
metadata:
  version: "1.0.0"
---

# /personal-glossary: own definition -> Wikipedia-anchored entry

## Goal
Build a personal glossary of ideas defined in your own words, cross-checked against public prior art so you know what already exists and what is genuinely new.

## Input
A concept name and the user's definition in their own words, plus the path to `glossary.md`. Definition still fuzzy? Ask one clarifying question before saving and stop.

## Steps
1. **Headline the definition verbatim.** Capture the user's definition in one crisp sentence using their own words.
2. **Search and read Wikipedia directly.** Search Wikipedia for the concept and **read the actual article**, never just search snippets.
   - Link the **idea or work**, never a person (for example, link *Systemantics* rather than a biography page if a law lives inside a work).
   - If a closely related concept is a better match, use it and explain why.
   - Be an honest skeptic: if Wikipedia contradicts the user's definition, say so plainly.
3. **Handle frontier ideas carefully.** If no article matches, search at least twice more with alternate wording and adjacent concepts before calling it new. Often the underlying idea exists and only the framing or application is new — state which. If still uncovered:
   - Save with `Source: none found` (or nearest article), `Status: frontier`, and `Nearby:` listing the closest Wikipedia articles.
   - Note in one line that Wikipedia's No Original Research policy (`WP:NOR`) accepts only ideas published in reliable external sources, so original ideas belong in an essay, talk, or paper first — never edit Wikipedia directly.
4. **Check for duplicates before writing.** If the heading already exists in `glossary.md`, show the old definition and ask whether to replace it or append a dated revision.
5. **Insert alphabetically and confirm.** Add or update the entry in alphabetical order and reply in one line with what was saved and the overlap.

## Output
One alphabetical Markdown entry in `glossary.md`:
```markdown
## <Concept>
- **My definition:** <one sentence in the user's words>
- **Source:** [Wikipedia: <Article>](https://en.wikipedia.org/wiki/...)
- **Overlap:** <one line: already covered, partial overlap, or frontier>
- **Added:** <YYYY-MM-DD>
```

## Constraints
- **Never invent or guess a URL:** open and verify every Wikipedia article before linking.
- **Link ideas, never people:** avoid biography links when a concept or work article exists.
- **Public concepts only:** never store private personal details, confidential work data, or entries about other people's private lives.
- **Never edit Wikipedia** on the user's behalf.
