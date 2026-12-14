# Troubleshooting

**Step one, always:** run `n1 report` (or the **N1 — отчёт** desktop shortcut on Windows). A report arrives in Saved Messages: lines with ❌ say what's wrong and what to do. Forward it to whoever helps you; it contains no secrets.

## "N1 запущен ✅" never arrived

1. `n1 doctor`: fix any line that isn't `OK`.
2. Check you didn't pause it: `n1 resume`.
3. Restart: `n1 restart` (Windows: **N1 — перезапуск** shortcut).

## Nom is silent in a chat

- Is the chat allowed? `n1 allow "Chat name"`
- Is it paused? `n1 resume`
- Did **you** write the message, starting with a trigger word? It ignores other people's messages.
- Public group or channel? Those are blocked by design.

## Reply says `Не получилось выполнить: …`

This means "Couldn't complete"; the reason follows the colon. Most often **Claude Code isn't logged in**: run `claude` in a terminal, log in, retry the task.

## Telegram login failed

**Wait an hour.** Don't retry in a row: Telegram treats rapid logins as an attack. Check the phone format (`+` and country code) and your 2FA password.

## `n1` command not found

- **Windows:** `%USERPROFILE%\.n1\venv\Scripts\n1.exe <command>`
- **macOS/Linux:** add `export PATH="$HOME/.local/bin:$PATH"` to `~/.zshrc` / `~/.bashrc`, then open a new terminal.

## Windows: update failed with "n1-kit in use" and the folder is empty

Close any terminal or editor open inside `%USERPROFILE%\n1-kit`, then run the install line again:

```powershell
irm https://n1.marshub.uz/install.ps1 | iex
```

Your login and settings are kept.

## Windows: "Python not found"

Install Python 3.11+ from [python.org](https://www.python.org/downloads/) with **"Add python.exe to PATH"** ticked, then run the install line again.

## Voice messages are ignored

You need Telegram Premium, or `transcribe_cmd` set in [config](configuration.md).

## Still stuck?

- Problems with N1 itself: [upstream issues](https://github.com/ryuldashev/n1-kit/issues). Attach your `n1 report`, **never** your `~/.n1` files.
- Problems with this guide: [open an issue here](https://github.com/soultano/nom-guide/issues).
