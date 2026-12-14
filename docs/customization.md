# Customization

Nom's brain is Claude Code running in your **work folder**. Everything Claude Code reads there shapes the agent, so you can give it a role, rules and skills without touching N1's code.

> ⚠️ Don't edit files inside N1's own install (`~/n1-kit`, `~/.n1/venv`, folders marked `.n1-managed`): updates overwrite them.

## 1. Instructions: `CLAUDE.md`

Create `CLAUDE.md` in the work folder. Start with our **[template](../templates/CLAUDE.md.example)**.

Good things to put there:

- **Who you are**: name, job, languages, time zone
- **Tone**: short answers, bullet lists, no fluff
- **Roles per chat**: e.g. "in group `-100…` act as product manager: read the last 50 messages first, separate decided from open, propose priorities"
- **Memory**: "save decisions from that group to `vault/decisions`, check them before answering"
- **Boundaries**: "never message clients without asking me"

Scope it so it applies only to Nom, because your normal Claude Code sessions read the same file:

```markdown
This section applies only when you run as the Telegram agent N1
(a chat_id is given and `n1 send` / `n1 read` are available).
```

Find a chat id: `n1 find "Chat name"`.

## 2. Skills

Claude Code skills in `~/.claude/skills/<skill-name>/SKILL.md` are available to Nom too. Keep your own skills in your own folders; shared N1 skills (`n1-*`) are managed by updates.

Ready-made: the **[self-learning skill](self-learning.md)** makes Nom remember your corrections and improve over time, all on your machine.

## 3. Obsidian as long-term memory

Add your vault to `vaults` in [config](configuration.md). Then ask:

- `Nom, save this decision to decisions/2026-12 pricing.md`
- `Nom, what did we decide about pricing last month?`

## 4. Scheduled tasks

Nom reacts to messages. For something every morning (e.g. a 9:00 task digest to a group), use your OS scheduler (Windows Task Scheduler or cron) to run a script that calls `claude -p "…"` and posts the result with `n1 send`.
