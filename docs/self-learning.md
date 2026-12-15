# Self-learning

Nom can get better the more you use it: it writes down what worked, remembers your
corrections, and checks those notes before answering. The notes live **in your own
Obsidian vault** and are shared with no one else. (As with every task, the text Nom
actually works on is read by your AI provider — Claude or DeepSeek — to do the job; the
notes are not uploaded or sent anywhere beyond that.)

## What it does

| | |
|---|---|
| 📓 **Logs each task** | A one-line diary entry: what the task was and how it went |
| 🧠 **Remembers corrections** | "shorter", "write formally to this client", "check the vault first" become rules it follows |
| ✅ **Consults before answering** | It skims its rules so it behaves consistently |
| 🗓 **Weekly digest** | Condenses lessons into rules and tells you what it learned |

Everything lives in `<your vault>/nom/learning/` as plain Markdown you can read and edit.

## Enable it (2 minutes)

The skill is a file Claude Code reads. Install it into your skills folder:

**Windows (PowerShell):**

```powershell
irm https://raw.githubusercontent.com/soultano/nom-guide/main/tools/install-skill.ps1 | iex
```

**macOS / Linux:**

```bash
curl -fsSL https://raw.githubusercontent.com/soultano/nom-guide/main/tools/install-skill.sh | bash
```

This copies the `nom-self-learning` skill into `~/.claude/skills/`. (Prefer to do it by
hand? Copy [`skills/nom-self-learning/`](../skills/nom-self-learning/) into
`~/.claude/skills/nom-self-learning/`.)

Then add a line to your [`CLAUDE.md`](customization.md) so Nom turns it on:

```markdown
## Self-learning
Use the `nom-self-learning` skill: log outcomes, capture my corrections as rules,
consult them before answering, and keep a weekly digest. Keep it all in my vault.
```

Make sure your vault is listed in `vaults` in [config](configuration.md). Done.

## Keeping the skill up to date

Our guide improves over time. To pull the latest version of the skill, just run the
same install command again. It's always **your** choice to update; nothing updates
behind your back.

## Privacy

- Learning notes stay in your vault and are never shared with third parties. Like any task, their text is read by your AI provider (Claude/DeepSeek) when Nom uses them — nothing goes beyond that.
- Nom stores lessons and preferences, never passwords, keys, or verbatim private
  messages.
- Say "forget that" and it removes the matching rule.

See also: [Feedback](feedback.md) for how to (optionally) report a problem so we can fix it.
