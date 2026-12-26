---
name: "file-layout"
description: "Use when deciding where a new file, folder, or log belongs, splitting a growing log, or safely moving an existing path across a multi-tool workspace. Not for simplifying specs or code, drawing workflow diagrams, or editing file content."
metadata:
  version: "1.0.0"
---

# /file-layout: placement or path move -> decided tree & move plan

## Goal
Place files, logs, and folders into decided homes and repeatable patterns so you stop reinventing folder structure on every project.

## Input
A layout question, new folder or log request, or path move — plus your workspace's decided homes table if one already exists. Missing real data or names? Scaffold with placeholders; never wait on real data.

## Steps
1. **Route by artifact class (default homes table — customize once for your stack):**

   | Artifact class | Default home |
   | --- | --- |
   | Tasks & active status | Issue tracker (not ad-hoc markdown checklists) |
   | Living docs & personal notes | Structured notes folder (for example `docs/` or `notes/`) |
   | Exports, reports & scratch | Scratch folder outside the git repo |
   | Code, scripts & skills | The git repository |
   | Agent memory & local state | Dedicated local agent-state folder |
   | Secrets & credentials | Never in any repo or shared folder |

2. **Apply five structural patterns:**
   - **Growing logs:** one file per day at `<log>/YYYY/MM/YYYY-MM-DD.md` (create only on active days); avoid weekly or monthly monoliths.
   - **Single source:** one master plus symlinks or generated copies — never hand-synced duplicates.
   - **Self-describing folders:** add a short `README.md` in each new folder.
   - **Generated files:** top `"Do not edit"` banner naming source and generator.
   - **Placeholders first:** scaffold with made-up sample data; never wait on real data.

3. **Move a path safely:**
   - Plain fixed-text search the repo and agent configs for every reader and writer.
   - Update all repo, script, and skill references in the same change.
   - Preview destructive moves (deletes or overwrites) and wait for explicit approval.
   - Notify external agents about their own local configs instead of editing them directly.

4. **Ask only for user-facing choices.** If the homes table and patterns decide it, return or create it without asking. Otherwise offer **one recommendation** and **at most one alternative**, each with a small tree.

## Output
- **New layout:** decided path plus a small example tree (`README.md` + placeholder files).
- **Path move:** reader/writer list, same-change update plan (with preview if destructive), and external notices.
- **User-facing choice:** one recommendation + at most one alternative, each with a small example tree.

## Constraints
- **Never store secrets** in any repository.
- **No hand-synced duplicates** and no waiting for real data before scaffolding.
- **No silent overwrites or deletions:** preview exact changes before moving over existing files.
- **No regexes** in path-search steps; use plain fixed-text search and review matches.
