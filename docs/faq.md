# FAQ

**Is it a Telegram bot?**
No. It's a program on your computer logged into your own account (a "userbot"), so it works in your real chats. An optional [regular bot](telegram-bot.md) can be added for a private chat.

**How much does it cost?**
N1 is free and open source (MIT). You pay only for the AI: a Claude subscription, or DeepSeek API usage.

**Does my data go to a server?**
Your Telegram session, files and notes stay on your computer. Task text goes to the AI provider you chose (Anthropic or DeepSeek), as with any Claude Code use. The installer, on every OS, sends anonymous install statistics; opt out with `N1_NO_TELEMETRY=1`.

**Can it get my Telegram account banned?**
It uses the official Telegram API with your own keys. Follow the rules: don't spam, don't retry logins rapidly, don't run the session on two devices.

**Does it work when my computer is off?**
No. Use an always-on machine: a mini PC, an old laptop, a home server.

**What languages does it understand?**
Any language Claude understands. N1's own interface (installer, statuses) is currently in Russian; this guide translates it.

**Can my friends use my Nom?**
By default no — it works for you. But you can grant specific people access with `n1 trust`: level 2 lets someone send it text tasks. Friends can also install their own, and the two agents can talk by full name when the receiver trusts the sender (`n1 trust`).

**Can I use it in a work group?**
Yes: `n1 allow "Group"`. Everyone sees its replies, and only *your* messages with a trigger start it. Give it a role there via [CLAUDE.md](customization.md).

**Mac, Windows, Linux?**
All three. Windows runs natively, no WSL or admin rights needed.

**Who makes N1?**
Ruslan Yuldashev, [ryuldashev/n1-kit](https://github.com/ryuldashev/n1-kit). This repo is an independent user guide.
