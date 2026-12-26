---
name: "review"
description: "Use when critiquing an essay, plan, spec, or code diff for how it could be better or whether its logic holds. Not for fact-checking claims or verifying acceptance criteria."
metadata:
  version: "1.0.0"
---

# /review: work + lens -> unanchored critique

## Goal
Deliver one independent, unanchored critique that tests logic and quality without conflating improvement ideas with fact-checking.

## Input
- **Work:** file path, diff, URL, or pasted text (read all of it).
- **Goal (optional):** what the work is for; if omitted, use its stated Why or judge it by what it claims to be.
- **Lens (optional):** `essay`, `plan/spec`, `code`, a custom work type, or a single finding type (`logic`, `risk`, etc.). Auto-select by work type if omitted.

## Steps
1. **Sort every statement first:**
   - **Fact** (evidence could disprove it): do not declare true or false; group doubtful claims into one `fact-check` finding.
   - **Logic** (draws a conclusion via "so", "if", "unless", "because"): assume premises true and test whether the conclusion follows (watch for reversed conditionals, contradictions, all-vs-some leaps, and likely stated as certain).
   - **Opinion** (value, taste, or prediction): judge whether it is persuasive and serves the goal.
   Split mixed sentences; treat ambiguous lines as facts.
2. **Apply the matching lens (logic is always on):**
   - **essay:** `logic`, `argument`, `evidence`, `structure`, `voice`, `line-edit`, `fact-check` (`Where` = paragraph number).
   - **plan / spec:** `minimal` (smallest cut, reuse), `clarity`, `risk` (irreversible/regression), `bias` (name bias + Wikipedia link + counterexample), `logic`, `fact-check` (`Where` = section heading).
   - **code:** `logic`, `correctness`, `security`, `performance`, `maintainability`, `tests`, `fact-check` (`Where` = `file:line`; check plan alignment, architecture, and test quality).
   - **other:** `logic`, `fact-check`, plus 2 to 5 named types with the sharpest locator available.
3. **Rank and cap findings.** Keep at most 10 findings ordered `high -> low` (`high` = misses goal or misleads; `medium` = clearly worse than needed; `low` = polish). Group all typos into one `line-edit` finding. Give a concrete `Fix` with at most one replacement sentence (for new paragraphs, say what it must do instead of writing it).

## Output
Return only this exact shape, nothing before or after:
```markdown
# Review: <reviewer-id>

**Verdict:** <ship as is | ship after fixes | needs a rethink>: <one reason>

## Findings

### F1: <title, 8 words max>
- **Where:** <locator>
- **Type:** <one type from lens>
- **Severity:** high | medium | low
- **Problem:** <1-3 sentences>
- **Fix:** <one concrete change>
```

## Constraints
- **Unanchored independence:** never read prior reviews, feedback sections, or review history on the work.
- **Read-only:** edit no files, make no commits, and do not look up or verify external facts.
- **Strict contract:** every finding needs all five fields in order; never declare a fact true or false.
