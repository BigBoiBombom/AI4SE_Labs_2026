---
name: submission-check
description: Check a course task's submission against the brief's OUTPUT section and points, and list what is missing. Use when the user asks if a task is done or ready to submit, or to check a task folder.
---

# Submission check

1. Find the brief: `Week_XX_*/Assignments/Task_N/Task_N.md` (Week 05: `Tasks/Task_N.md`).
   If the week or task is unclear, ask.
2. Read the brief, especially the `## OUTPUT:` section. Note any "keep until the end"
   requirements and the alternative output (the "if not supported" report).
3. List the task folder and read every submission file (reports, scripts, data).
   Files the brief points to elsewhere (e.g. `.claude/...`) count too, so check that they exist.
4. Report with `templates/checklist.md`:
   - each required output: present / missing / partial, with the file path
   - mismatches, e.g. a report naming a file that doesn't exist
   - screenshots: only say whether the file exists. Never create or describe one you haven't seen.
5. Don't edit anything. Suggest fixes and let the user decide.
