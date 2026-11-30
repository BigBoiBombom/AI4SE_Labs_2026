# Task 6 - Conversation with subagents

Assistant: Claude Code. The main agent runs on Claude Opus 5.5 and the subagents on Claude Haiku.

---

## Me

> Create a Haiku subagent for checking submissions, then spawn one per Week 08 task 1–5 (max 5, read-only, short reports) and summarize what's missing.

## Claude (main agent)

**Step 1 – created the subagent definition** at `.claude/agents/submission-checker.md`:

```markdown
---
name: submission-checker
description: Read-only check of one course task's submission against its brief's OUTPUT section. Give it the week and task number. Returns a short checklist.
model: haiku
tools: Read, Glob, Grep
---

You check whether ONE course task is ready to submit. You never edit or create files.

1. Read the brief (`Week_XX_*/Assignments/Task_N/Task_N.md`), especially `## OUTPUT:`.
   Note any "keep until the end" requirement.
2. List the task folder and read each submission file. If a report points to files elsewhere
   (e.g. `.claude/...`), check that they exist.
3. Screenshots: only check that the file exists. Never describe or invent one.
4. Reply in under 150 words using this format:

Task N: ready / not ready
- <required output>: present / missing / partial (path)
- Mismatches: <report vs. real files, or none>
- Keep: <what must stay until the end, or nothing>
```

**Step 2 – spawned 5 subagents in parallel**, one per task. Each was a read-only agent on the Haiku model with this prompt:

> Follow the instructions in `.claude/agents/submission-checker.md` exactly (read it first). Check Week 08, Task N (folder `Week_08_Dissecting/Assignments/Task_N`). Read-only. Under 150 words.

(New agent types are only registered when a session starts, so Claude couldn't call `submission-checker` by name in this session. It started read-only Haiku agents and told them to follow the definition file instead.)

Claude's reply while waiting:

> I created the subagent definition at `.claude/agents/submission-checker.md`. … They're running in parallel now. I'll write the summary of what's missing once all five have reported back.

---

## Subagent reports (as they came back)

**Task 1** (4 tool calls, ~8 s, 43k tokens)
> Task 1: not ready
> - Screenshot with highlighted change: missing. No .png exists in Week_08_Dissecting/Assignments/Task_1 (folder contains only Task_1.md and Task_1_report.md).
> - Short report (alternative, only if the assistant lacks the feature): present (Task_1_report.md), but not applicable, since Claude Desktop supports Settings > Instructions for Claude.
> - Mismatches: the report describes a supported, edited instruction, but the required screenshot of that edit is absent.
> - Keep: the edited "Instructions for Claude" text must stay in Settings until the end of the assignment.

**Task 4** (5 tool calls, ~8 s, 43k tokens)
> Task 4: ready
> - Screenshot of editing the new profile (output style): present (Task_4/concise-bullets_creation.png). Existence checked only, not described.
> - Report (Task_4_report.md): present. It says Claude Code has no "profiles" and uses a custom output style instead.
> - Referenced file: .claude/output-styles/concise-bullets.md exists.
> - Mismatches: none found.
> - Keep: the "Concise Bullets" output style must stay until the end of the assignment.

**Task 2** (5 tool calls, ~9 s, 43k tokens)
> Task 2: ready
> - Screenshot of creating the slash command: present (Task_2\task-report_creation.png). Existence checked only, not described.
> - Short report alternative: not needed.
> - Mismatches: none found. The `/task-report` command exists at .claude\commands\task-report.md.
> - Keep: the `/task-report` slash command must stay until the end of the assignment.

**Task 3** (7 tool calls, ~11 s, 44k tokens)
> Task 3: ready
> - AGENTS.md files: present (root plus Week_03, 04, 05, 06 and 08).
> - Short explanation: present (Task_3\Task_3_report.md).
> - Mismatches: none. Its claims about Claude Code behavior (e.g. v2.1.277) were not verified against external sources.
> - Keep: the six AGENTS.md files.

**Task 5** (9 tool calls, ~15 s, 45k tokens)
> Task 5: ready
> - Simple new skill: present (.claude/skills/submission-check/SKILL.md, plus templates/checklist.md). Frontmatter has name and description.
> - Mismatches: none. The brief's example path is .kilo/, but for Claude Code .claude/skills/ is correct.
> - Keep: nothing.

---

## Claude (main agent) – final summary

Before summarizing, Claude checked two results itself: that Task 1 really has no `.png`, and that the Task 4 report no longer names a screenshot file, so there was no mismatch.

> All five Haiku subagents reported back. Only Task 1 is missing something: its screenshot.
>
> | Task | Status | What's missing |
> |---|---|---|
> | 1 | ❌ Not ready | Screenshot of the highlighted change in the system prompt (Settings → Instructions for Claude) |
> | 2 | ✅ Ready | Nothing. Keep `/task-report` until the end |
> | 3 | ✅ Ready | Nothing. Keep the 6 AGENTS.md files until the end |
> | 4 | ✅ Ready | Nothing. Keep the output style until the end |
> | 5 | ✅ Ready | Nothing |
>
> The subagents only checked that each image file exists. Nobody looked at what's in them.
>
> **Usage:** 5 subagents ran in parallel, each finishing in about 8–15 seconds. In total they used about 218k tokens and 30 tool calls. Each report was under 150 words, so only those short reports came back into the main conversation, not the file contents.

---

## Constraints I set

- **Count:** at most 5 subagents, one per task.
- **Model:** the cheap Haiku model for the bulk work. The main model only coordinated and checked results.
- **Access:** read-only tools (`Read`, `Glob`, `Grep`), so the subagents couldn't change anything.
- **Output:** each report under 150 words, which kept the main agent's context small.
