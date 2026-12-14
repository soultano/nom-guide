# Configuration

Settings live in **`~/.n1/config.json`** (Windows: `%USERPROFILE%\.n1\config.json`). The file is re-read on every message, so there's no restart needed (except for `max_parallel`).

| Field | Meaning | Example |
|---|---|---|
| `owner_name` | Your name; used in the signature *"— ассистент <name>"* | `"Rustem"` |
| `triggers` | Words that call the agent | `["ном", "nom", "n1", "н1"]` |
| `allow_chats` | Chat ids where it replies (easier: `n1 allow`) | `[-1001234567890]` |
| `saved_mode` | `all`: every Saved Message is a task; `trigger`: only with a trigger word | `"all"` |
| `model` | Claude model | `"sonnet"`, `"opus"`, `"haiku"` |
| `provider` | AI provider | `"anthropic"` or `"deepseek"` |
| `workspace` | The agent's work folder | `"C:\\Users\\me\\nom"` |
| `vaults` | Obsidian folders it may write to | `["C:\\Users\\me\\vaults\\main"]` |
| `timeout_sec` | Max thinking time per task (default 15 min) | `900` |
| `transcribe_cmd` | Your speech-to-text command (if no Telegram Premium) | |
| `max_parallel` | Tasks at once (needs `n1 restart`) | |

> Keep the JSON valid: commas between fields, double quotes, `\\` in Windows paths. Run `n1 doctor` after editing.

## Choosing a model

- **sonnet**: the balanced default for everyday tasks
- **opus**: hardest tasks; uses your subscription limits faster
- **haiku**: quick and light

## Using DeepSeek instead of Claude

1. Set `"provider": "deepseek"` in config.
2. Put your key in `~/.n1/deepseek.key` (macOS/Linux: `chmod 600 ~/.n1/deepseek.key`), or set the environment variable `DEEPSEEK_API_KEY`.

Your personal Claude settings stay isolated in `~/.n1/claude-ds`. Never paste the key into a chat.
