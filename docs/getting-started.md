# Getting started

## How to call Nom

Start **your own** message with a trigger word:

```
Nom, summarize this week's notes in my vault
Ном, сколько будет 15% от 2 400 000?
N1, remind me what I promised Alia yesterday
```

Default triggers: `ном`, `nom`, `n1`, `н1`, case-insensitive. You can change them in [config](configuration.md).

You can also call the agent by its **full name**: *Nom* plus a patronymic made from your name (Tahir → *Ном Тахирович*). Rename it with `n1 name "New Name"`.

## Where Nom listens

| Place | How it works |
|---|---|
| **Saved Messages** | Every message is a task by default; no trigger needed. Restrict it with `"saved_mode": "trigger"`. |
| **Chats you allowed** | Only your messages that start with a trigger. Allow a chat with `n1 allow "Chat name"`. Everyone in the chat sees the reply. |
| **Reply** | Reply to someone's message with just `Nom`, and the agent works on *that* message |
| **Your bot** | A private chat with your own bot, see [Your own bot](telegram-bot.md) |

## Reactions

| | Meaning |
|---|---|
| 👀 | Took the task |
| 👌 | Done |
| 🤷 | Couldn't do it; the reply explains why after `Не получилось выполнить:` ("Couldn't complete:") |

## Ideas for first tasks

- `Nom, find the chat with Alia and show me her last 10 messages`
- `Nom, write a note "Ideas" in my vault with these three points: …`
- `Nom, tell Alia I'll be 15 minutes late`. It only messages people when you ask explicitly and name them.
- Reply `Nom` to a long message: *"help me answer politely"*
- `Nom, what files changed in my Projects folder today?`
- `Nom, plan my week from the tasks in my vault`

## Voice

Voice messages to Nom are transcribed with **Telegram Premium**. Without Premium, set your own speech-to-text command (`transcribe_cmd` in config); otherwise voice messages are ignored.

## Pausing

```bash
n1 pause    # instant: Nom ignores everything and sends nothing
n1 resume   # back to work
```

Next: [all commands](commands.md) · [give Nom a role](customization.md)
