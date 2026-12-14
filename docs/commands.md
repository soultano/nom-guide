# Commands

Run them in a terminal. On Windows, if `n1` isn't on PATH, use `%USERPROFILE%\.n1\venv\Scripts\n1.exe`.

`find`, `read` and `send` go through the running agent, so there's no second Telegram login. The agent uses the same commands itself.

## Health

| Command | What it does |
|---|---|
| `n1 doctor` | Health check: what works, what doesn't, what to do |
| `n1 report` | Health plus recent log lines, sent to your Saved Messages so you can forward them to whoever helps you |
| `n1 logs` | Recent log lines in the terminal (`~/.n1/n1.log`) |
| `n1 verify` | Final check: `doctor` plus "the daemon answers" |
| `n1 restart` | Restart the agent |

## Control

| Command | What it does |
|---|---|
| `n1 pause` | Instant kill switch: nothing is processed or sent. Same as creating an empty file `~/.n1/PAUSE`. |
| `n1 resume` | Undo pause |
| `n1 service install` / `uninstall` | Turn autostart on or off |

## Chats and messages

```bash
n1 find Alia              # find a chat
n1 read Alia -n 10        # last 10 messages
n1 send Alia "On my way"  # send a message
```

## Permissions

| Command | What it does |
|---|---|
| `n1 allow "Chat name"` | Let Nom reply in this chat (everyone sees replies) |
| `n1 allow "Chat name" --remove` | Revoke |
| `n1 trust "Name"` | Level 1 (default): a friend may ask your agent about its health and version by DMing you *"Nom Tahirovich, how are you?"*. Nothing else: no chats, files or notes. You get a note in Saved Messages each time. |
| `n1 trust "Name" 2` | Level 2: also lets them give your agent **text tasks**. Grant only to people you fully trust. |
| `n1 trust "Name" 0` | Revoke trust |
| `n1 trust` | List trusted people |
| `n1 share "Name" email` | Let the agent give this guest a specific piece of your data (e.g. your email). Close with `--remove`. |

## Identity

| Command | What it does |
|---|---|
| `n1 name "Full Name"` | Rename the agent |
| `n1 bot` | Connect your own bot (asks for the token, input hidden) |
| `n1 bot status` / `n1 bot off` | Check or disconnect the bot |

## Updates

```bash
n1 updates kit auto     # program updates: auto (default) | ask | off
n1 updates skills ask   # shared skills:   auto (default) | ask | off
```

With `ask`, Nom asks in Saved Messages; reply `обновление да` (update yes) or `обновление нет` (update no). Your consent covers that one version only.

## Setup (rarely needed)

| Command | What it does |
|---|---|
| `n1 init` | First-time setup (the installer runs it) |
| `n1 login` | Log in again. ⚠️ Run `n1 pause` and `n1 service uninstall` first, and never while the agent is running |
| `n1 cleanup` | Remove leftovers of old installs (`--backup` first copies login, settings and keys to `~/.n1/backup-*`) |
| `n1 run` | Run the agent in the foreground (debugging) |
| `n1 migrate-wsl` | Move an old WSL install to native Windows |
