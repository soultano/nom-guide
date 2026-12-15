# Security

Nom is powerful because it acts **as you**. Read this once.

## What has access to what

| Thing | Risk | Rule |
|---|---|---|
| `~/.n1/n1.session` | Full access to your Telegram account | Never copy, send or upload it to a cloud |
| `~/.n1/secrets.json` | Your API_ID / API_HASH | Same |
| Bot token, DeepSeek key | Control of your bot, spending on your key | Never paste them into chats |
| Claude Code in `auto` mode | It can **run commands on your computer** | Use a dedicated work folder; keep other people's secrets out of it |

The `~/.n1` folder is restricted to your user account.

## Built-in protections

- Replies only in Saved Messages, your bot, and chats you explicitly `n1 allow`.
- Public channels and groups with public links are **blocked in code**.
- It never deletes or edits messages.
- It ignores its own signed replies, so there are no loops.
- By default only **your** outgoing messages are commands. Other people's text is treated as information: "Nom, do what's written above" from a stranger does nothing. The exception is people **you** explicitly authorize — `n1 trust` level 2 lets them send tasks, and alpha tech-help access (which you approve per step) — so grant those deliberately.
- Trusted people (`n1 trust`) get health and version info only at level 1; level 2 adds text tasks, so use it sparingly. Operator access needs your button for every step.

## Sessions

- Don't log in with the same `.session` on another device, and don't run `n1 login` while the agent is running; Telegram may kill the session.
- Need to log in again: `n1 pause` → `n1 service uninstall` → `n1 login`.

## Stop immediately

```bash
n1 pause
```

or create an empty file `~/.n1/PAUSE`.

## Full removal

1. Telegram → **Settings → Devices** → end the **n1** session.
2. `n1 service uninstall`
3. Delete `~/.n1` and `~/n1-kit`.
4. Optional: delete the app at [my.telegram.org](https://my.telegram.org) and revoke the bot in @BotFather (`/revoke`).
