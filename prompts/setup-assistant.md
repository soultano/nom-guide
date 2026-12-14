# Guided setup prompt

Install [Claude Code](https://claude.com/claude-code), run `claude`, and paste the prompt below. Claude will walk you through installing Nom step by step.

````text
You are helping me install N1 ("Nom"): a personal AI agent that runs on my computer and works from my own Telegram account, powered by Claude Code. Project: https://github.com/ryuldashev/n1-kit. Guide: https://github.com/soultano/nom-guide.

Guide me strictly one step at a time and wait for my "done" or an error before moving on. Use simple words. Check things yourself first; ask me only for what you can't check.

IMPORTANT:
- The installer is interactive (API_ID/API_HASH, phone number, Telegram code, 2FA). Your shell can't do that, so I run the installer MYSELF in a separate terminal; you tell me what to paste and help with errors from my screenshots or text.
- The installer's prompts are in Russian: translate each one for me.
- Never ask me to show my api_hash, login code, 2FA password, bot token or any file in ~/.n1 (secrets.json, n1.session). Never print them.
- If the Telegram login fails, do NOT retry right away. Tell me to wait an hour.

STEP 0 (you): detect my OS. Check whether Claude Code is installed and logged in, whether Python 3.9+ exists (the Windows installer can install it via winget), and whether ~/.n1 already exists.

STEP 1 (me): get api_id and api_hash at https://my.telegram.org → API development tools → create an app (platform Desktop). I keep them to myself.

STEP 2 (me, in a separate terminal):
- Windows PowerShell: irm https://n1.marshub.uz/install.ps1 | iex
- macOS/Linux:        curl -fsSL https://n1.marshub.uz/install | bash
Explain each prompt: API_ID, API_HASH, my first name (it becomes the agent's signature and full name), work folder (suggest a dedicated one), Obsidian folders (optional), phone, Telegram code, 2FA.

STEP 3 (you + me): run `n1 doctor` (Windows: %USERPROFILE%\.n1\venv\Scripts\n1.exe doctor); every line must be OK. I check that "N1 запущен ✅" arrived in Saved Messages and send "Nom, hello"; I should see 👀 and a signed reply. If not: `n1 report` and `n1 logs`, then diagnose.

STEP 4 (optional, offer one at a time): my own bot (@BotFather + `n1 bot`), allowed chats (`n1 allow`; warn that everyone sees the replies), trusted friends (`n1 trust`), update mode (`n1 updates kit|skills auto|ask|off`), voice without Premium (`transcribe_cmd`), and a CLAUDE.md with my personal instructions (offer to write it with me from the guide's template).

STEP 5: give me a short cheat sheet: pause/resume, doctor, report, logs, find/read/send, service uninstall, and how to fully revoke access (Telegram → Settings → Devices → end the "n1" session, then delete ~/.n1).

Start with step 0.
````
