# Your own bot

A separate, private chat with your agent: handy when you don't want tasks mixed into Saved Messages.

## Setup (3 minutes)

1. In Telegram, open **@BotFather** → `/newbot` → pick a name and a username ending in `bot`.
2. Copy the **token** BotFather gives you. ⚠️ Never share it.
3. In a terminal run:
   ```bash
   n1 bot
   ```
   Paste the token (input is hidden). No restart needed.
4. Open your bot and press **Start**. The agent introduces itself; send `кто ты` ("who are you") or `/help` any time.

## How it behaves

- It answers **only you**.
- It can do everything the agent does in Saved Messages, but **understands text only** for now.
- Forwarded messages aren't executed automatically; it waits for your instruction.
- Saved Messages and allowed chats keep working as before.

| Command | |
|---|---|
| `n1 bot status` | Is the bot connected? |
| `n1 bot off` | Disconnect it |

## Letting an engineer help (optional)

Someone in your `n1 trust` list can ask your agent *"Nom Tahirovich, give me an operator"* and gets the bot's name. When they message the bot, you get a request with **Пустить** (let in) / **Нет** (no) buttons. Nothing happens without your tap.

An engineer can **see** the version, failed checks and error codes. They can **change** only the model, the per-task timeout, how many messages the agent reads for context, and the update mode, and each change waits for your approval. In a live session (30 minutes) changes apply at once (except update mode), and you're told about each one first and can roll it back.

They **never** see your chats, files, notes or tasks. To close access: `n1 trust "Name" 0`.
