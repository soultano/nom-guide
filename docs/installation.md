# Installation

About 15 minutes. You do it once; updates install themselves afterwards.

- [Before you start](#before-you-start)
- [Step 1: Get your Telegram API keys](#step-1--get-your-telegram-api-keys)
- [Step 2: Install Claude Code](#step-2--install-claude-code)
- [Step 3: Run the installer](#step-3--run-the-installer)
- [Step 4: Check that it works](#step-4--check-that-it-works)
- [Updating, reinstalling, removing](#updating-reinstalling-removing)

## Before you start

| You need | Notes |
|---|---|
| A computer that stays on | Windows 10/11, macOS, or Linux (a mini PC with Ubuntu/Debian works well). Nom works only while it's on and online. |
| A Claude subscription | Nom runs Claude Code under the hood. No subscription? Use a [DeepSeek key](configuration.md#using-deepseek-instead-of-claude). |
| Python 3.9+ | **Windows:** the installer installs it via `winget` if it's missing. **macOS:** `xcode-select --install`. **Linux:** `sudo apt install python3 python3-venv` |
| Your phone with Telegram | To receive the one-time login code |

## Step 1: Get your Telegram API keys

These let N1 connect to Telegram as *you*.

1. Open **https://my.telegram.org** and log in with your phone number (the code arrives in Telegram).
2. Click **API development tools**.
3. Create an app: any title and short name; platform **Desktop**.
4. Copy **api_id** (a number) and **api_hash** (a long string) somewhere safe.

> ⚠️ **Never share api_hash with anyone**, including people helping you install. It's a key to your account.

## Step 2: Install Claude Code

**Windows** (PowerShell):

```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS / Linux:**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Then run `claude` once in a terminal, log into your Claude account and close the window.

On Windows the N1 installer also tries to install Claude Code and Git for you, but logging in is always your job.

## Step 3: Run the installer

### Windows

Open **PowerShell** (Start → type `PowerShell`; no admin needed) and run:

```powershell
irm https://n1.marshub.uz/install.ps1 | iex
```

### macOS / Linux

```bash
curl -fsSL https://n1.marshub.uz/install | bash
```

### What the installer asks (prompts are in Russian)

| Prompt | What to enter |
|---|---|
| `API_ID` | The number from Step 1 |
| `API_HASH` | The string from Step 1 (input may be hidden) |
| Your name (`имя`) | Your first name. It's used for the signature and the agent's full name (e.g. *Ном Рустемович*, "Nom, son of Rustem") |
| Work folder (`рабочая папка`) | Where Nom works. Default: your home folder; a dedicated folder is safer |
| Obsidian folders | Optional; press Enter to skip |
| Phone number | Your Telegram number in international format, e.g. `+998901234567` |
| Code (`код`) | The login code Telegram sends you |
| 2FA password | Only if you have two-step verification enabled |

Then the installer:

- installs autostart, so Nom starts after reboot and restarts after a crash;
- on Windows, creates three desktop shortcuts: **N1 — отчёт** (report), **N1 — перезапуск** (restart), **N1 — обновить** (update);
- runs a final check.

> ⚠️ **Login failed?** Wait **an hour** before trying again. Repeated logins in a row look like an attack to Telegram and can get your account temporarily limited.

> 🧾 The installer (on every OS) sends anonymous install statistics. To opt out, set `N1_NO_TELEMETRY=1` before running it — on Windows `$env:N1_NO_TELEMETRY=1` in the same PowerShell window; on macOS/Linux prefix the command: `N1_NO_TELEMETRY=1 curl -fsSL https://n1.marshub.uz/install | bash`.

## Step 4: Check that it works

1. Within a minute, **"N1 запущен ✅"** appears in your Telegram **Saved Messages**.
2. Type there: `Nom, hello` (or `Ном, привет`).
3. You see 👀 (working), then a reply signed *"— ассистент <name>"*, then 👌.

Health check from a terminal:

```bash
n1 doctor
```

Every line should start with `OK`, ending with `Всё в порядке.` ("All good").

> **Windows: `n1` not found?** Use the full path: `%USERPROFILE%\.n1\venv\Scripts\n1.exe doctor`
> **macOS/Linux: `n1` not found?** Add `export PATH="$HOME/.local/bin:$PATH"` to `~/.zshrc` or `~/.bashrc` and open a new terminal.

Nothing arrived? See [Troubleshooting](troubleshooting.md).

## Updating, reinstalling, removing

| Task | How |
|---|---|
| Update now | Run the install line again, or (Windows) the **N1 — обновить** shortcut. Your login and settings are kept. |
| Automatic updates | On by default; see `n1 updates` in [Commands](commands.md#updates) |
| Clean reinstall (Windows) | `powershell -ExecutionPolicy Bypass -File $env:USERPROFILE\n1-kit\install.ps1 -Clean`. Keeps your Telegram login, config and keys. |
| Turn off autostart | `n1 service uninstall` |
| Remove completely | See [Security → Full removal](security.md#full-removal) |

**Where things live:**

| Path | What |
|---|---|
| `~/n1-kit` | The program |
| `~/.n1/` | Config, logs, Telegram session and keys (**private**) |
| `~/.n1/config.json` | Settings |
| `~/.n1/n1.log` | Log |
