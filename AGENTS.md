# AGENTS.md

Coursework repo for the AI4SE Labs 2026 course (AI for Software Engineering).
Each `Week_XX_<Topic>/` folder holds the lecturer's assignment briefs and my solutions.
Each week folder has its own `AGENTS.md` with week-specific notes.

## Layout
- `Week_XX_<Topic>/Assignments/Task_N/Task_N.md` is the assignment brief from the lecturer
  (Week 05 uses `Tasks/Task_N.md` instead). **Never edit briefs.** They come from the upstream course repo.
- Solutions sit next to the brief: reports, prompts, scripts and data.
- `Assessments/` holds grading feedback (human and model). Read only.
- `Claude outputs/` holds scratch drafts. Not a submission location.
- `.claude/commands/` holds custom slash commands (`/task-report <N>` drafts a Week 08 report).
- `.claude/skills/` holds the `architecture-proposal` and `adr-writer` skills (from Week 05)
  and `submission-check` (Week 08).
- `.claude/agents/` (subagents), `.claude/output-styles/`, `.claude/rules/` and `.mcp.json`
  (the local `task-files` MCP server) come from Week 08. Keep them in place.

## Conventions
- Reports: `Task_N_report.md` (older weeks use `report.txt` / `report.md`).
  Short, first person, plain language. Say which assistant was used (Claude desktop app / Claude Code).
- Never invent screenshots, results, or metrics. If an output is missing, say so.
- Every task brief ends with `## OUTPUT:`. That is what must be submitted. Check it first.
- Keep new files inside the task's own folder, not the repo root.

## Tooling
- Python 3, mostly standard library (`json`, `csv`, `sqlite3`, `argparse`, `unittest`).
- Scripts run from their own folder, e.g. `python calculate_row_f1.py`.
- Only `Week_06_Implementation/Assignments/Task_5/requirements.txt` has third-party deps.
- Secrets live in `.env` files (e.g. Week 06 Task 5). Never print, commit or copy them.
- OS is Windows. Use paths that work there and avoid symlinks.
