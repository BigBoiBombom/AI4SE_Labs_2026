# Task 4 - Custom profile (output style)

Claude Code doesn't have "profiles" per se. The closest thing is a **custom output style**, a Markdown file in `.claude/output-styles/` with a `name` and `description` at the top, and the text under that changes Claude's system prompt. You can switch between output styles in the settings dropdown, so it works like a mode you turn on and off.

**What I created:** an output style called **Concise Bullets** in `.claude/output-styles/concise-bullets.md`. It tells Claude to answer in short, structured bullet points and to go into detail only when I ask. This is basically my old preference from Task 1.