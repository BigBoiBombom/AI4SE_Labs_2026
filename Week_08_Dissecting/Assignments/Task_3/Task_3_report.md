# Task 3 - AGENTS.md

**How Claude Code supports it:** Claude Code's own file is `CLAUDE.md`. The built-in `/init` slash command scans the repo and creates a `CLAUDE.md`, not an `AGENTS.md`. Since v2.1.277 Claude Code also reads `AGENTS.md` natively, but only when there is no `CLAUDE.md` in the project. If you want both, you put `@AGENTS.md` on the first line of `CLAUDE.md`, or change the "Project instructions" setting in `/config`. Files in subfolders are only loaded when Claude first works with a file in that folder, so per-folder files don't fill the context at the start.

**How I created them:** No slash command makes `AGENTS.md`, so I just asked in the prompt. First I asked Claude to research how Claude Code handles `AGENTS.md` (it checked the official docs). Then I asked it to draft it. It looked through the repo structure and created:

- `AGENTS.md` in the root (repo layout, report conventions, tooling, rules like "never invent results" and "don't touch `.env`")
- one `AGENTS.md` per week folder (Week 03, 04, 05, 06, 08) with notes specific to that week

My repo has no `CLAUDE.md`, so Claude Code SHOULD read the root `AGENTS.md` directly from what I understand