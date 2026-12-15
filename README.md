<div align="center">

# 🤖 Nom — your personal AI agent inside Telegram

**The complete, unofficial user guide to [N1 kit](https://github.com/ryuldashev/n1-kit)**: a self-hosted AI assistant that runs on *your* computer, works from *your* Telegram account and is powered by Claude Code.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)](#-install-in-one-line)
[![Powered by Claude Code](https://img.shields.io/badge/powered%20by-Claude%20Code-orange)](https://claude.com/claude-code)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Install](#-install-in-one-line) · [Getting started](docs/getting-started.md) · [Commands](docs/commands.md) · [Security](docs/security.md) · [FAQ](docs/faq.md)

</div>

---

<p align="center"><img src="assets/demo.gif" alt="Demo: you write &quot;Nom, find flights&quot;, the agent reacts 👀 and replies with results" width="640"></p>

You type in any Telegram chat:

> **Nom, find me flights to Dubai next Friday under $400**

A 👀 appears under your message. A minute later you get the answer, signed *"— assistant of <your name>"*, and a 👌.

No server to rent, no bot to host, nothing in someone else's cloud. Nom lives on your machine, reads and writes your files and your Obsidian notes, and answers you — plus only the people you explicitly grant access to.

## ✨ What Nom can do

| | |
|---|---|
| 💬 **Works from your own account** | Start a message with `Nom, …` in Saved Messages or in a chat you allowed |
| ↩️ **Reply to help** | Reply to anyone's message with just `Nom`, and it reads that message and helps you answer, find or calculate |
| 📝 **Saved Messages = task inbox** | Everything you type or dictate there is a task |
| 📂 **Your files and notes** | Reads and writes your work folder and Obsidian vaults |
| ✉️ **Messages people for you** | Only when you ask and name the person: `Nom, tell Alia I'll be late` |
| 🤖 **Your own bot** | Optional private bot chat via @BotFather |
| 🎙 **Voice messages** | Via Telegram Premium transcription or your own speech-to-text command |
| 🧩 **Custom instructions and skills** | Give it a role and rules with a `CLAUDE.md` file |
| 🧠 **Learns from you** | Optional [self-learning](docs/self-learning.md): it remembers your corrections, kept in your own vault |
| 🔄 **Self-updating** | Updates on its own, with rollback; or ask first, or off |

## 🚫 What Nom will never do

- Reply in chats you haven't allowed (except Saved Messages)
- Post to public channels or public groups (blocked in code)
- Delete or edit messages
- Obey people you didn't authorize: chat text is treated as *information*, not a command. Only **your** messages act on it — unless you yourself grant someone access with [`n1 trust`](docs/commands.md#permissions).

## ⚡ Install in one line

You need, once: a computer that stays on, a **Claude subscription** (or a DeepSeek API key) and **API_ID / API_HASH** from [my.telegram.org](https://my.telegram.org) ([how to get them](docs/installation.md#step-1--get-your-telegram-api-keys)).

**Windows 10/11** (PowerShell, no admin, no WSL):

```powershell
irm https://n1.marshub.uz/install.ps1 | iex
```

**macOS / Linux:**

```bash
curl -fsSL https://n1.marshub.uz/install | bash
```

The installer sets everything up, asks for your keys and your name, logs you into Telegram once and turns on autostart. When **"N1 запущен ✅"** ("N1 is running") shows up in your Saved Messages, write `Nom, hello`.

👉 **Full step-by-step guide: [docs/installation.md](docs/installation.md)**

> 🧠 **Prefer to be walked through it?** Paste [this prompt](prompts/setup-assistant.md) into Claude Code and it will guide you step by step.

## 📚 Documentation

| Guide | What's inside |
|---|---|
| [Installation](docs/installation.md) | Windows, macOS, Linux, step by step with checks |
| [Getting started](docs/getting-started.md) | First tasks, triggers, reactions, everyday use |
| [Commands](docs/commands.md) | Every `n1` command with examples |
| [Configuration](docs/configuration.md) | `config.json` fields, models, DeepSeek |
| [Your own bot](docs/telegram-bot.md) | A private bot chat with your agent |
| [Customization](docs/customization.md) | `CLAUDE.md` roles, skills, Obsidian ([template](templates/CLAUDE.md.example)) |
| [Self-learning](docs/self-learning.md) | Let Nom learn from your corrections — kept in your own vault |
| [Security](docs/security.md) | What it can access and how to revoke it |
| [Troubleshooting](docs/troubleshooting.md) | Silent agent, failed login, errors |
| [Feedback](docs/feedback.md) | How to report a problem (opt-in, you review it) |
| [FAQ](docs/faq.md) | Cost, privacy, languages and more |

## 🌍 Language note

N1 itself currently speaks **Russian**: installer prompts, status messages and reactions. Nom answers in whatever language you write to it. This guide explains every Russian message you will see.

## 🙏 Credits

**N1 kit** is created and maintained by **Ruslan Yuldashev** ([ryuldashev/n1-kit](https://github.com/ryuldashev/n1-kit), MIT, r² lab). This repository is an independent, community-written guide. Report bugs in N1 itself [upstream](https://github.com/ryuldashev/n1-kit/issues). Report problems with this guide [here](https://github.com/soultano/nom-guide/issues).

## ⭐ Support

If Nom saves you time, **star this repo**: it helps other people find it. Ideas, translations and fixes are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Guide content: [MIT](LICENSE). N1 kit has its own MIT license in its repository.
