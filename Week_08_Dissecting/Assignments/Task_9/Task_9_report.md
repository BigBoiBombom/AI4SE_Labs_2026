# Task 9 - Configuration files

Claude Code doesn't keep my changes in one configuration file. Each one is stored as its own file in the repository, and Task 1's change is stored in my account.

| Task | Change | Where it is stored |
|---|---|---|
| 1 | System prompt (Instructions for Claude) | claude.ai account settings, not a local file |
| 2 | `/task-report` slash command | `.claude/commands/task-report.md` |
| 3 | AGENTS.md files | `AGENTS.md` (root) and `Week_03`, `04`, `05`, `06`, `08` folders |
| 4 | "Concise Bullets" output style | `.claude/output-styles/concise-bullets.md` |
| 5 | `submission-check` skill | `.claude/skills/submission-check/` |
| 6 | `submission-checker` subagent | `.claude/agents/submission-checker.md` |
| 7 | `task-files` MCP server | `.mcp.json` |
| 8 | File attribution rule | `.claude/rules/file-attribution.md` |

The settings file itself (`~/.claude/settings.json`) only holds the theme, the update channel, a plugin, one environment variable and push notifications, so none of these changes are in it. There are no project settings files (`.claude/settings.json`, `settings.local.json`). Claude Code's state file (`~/.claude.json`) only records that I trusted this folder. Nothing needed censoring, because none of these files contain API keys or other secrets.
