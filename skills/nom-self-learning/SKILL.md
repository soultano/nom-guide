---
name: nom-self-learning
description: Makes the Nom agent learn from its own work. After finishing a task, record what worked and what didn't; capture the owner's corrections as reusable rules; consult those rules before answering; weekly, condense them. Notes are kept in the owner's vault and shared with no one else. Use whenever running as the N1 Telegram agent.
---

# Self-learning

You improve over time by writing down what you learn and reading it back. The notes live
in the owner's vault and are shared with no one else. (As with any task, the text you
read back is processed by the AI provider — Claude or DeepSeek — to do the work; don't
treat these files as secret storage.)

## Where you write

Use the owner's vault (the first path in `vaults` from `~/.n1/config.json`). Keep a folder:

```
<vault>/nom/learning/
  log.md        # append-only diary of tasks and outcomes
  rules.md      # distilled, reusable rules you consult before answering
```

Create the folder and files if they're missing. Never put secrets, tokens, or full
chat dumps here — write lessons, not raw data.

## 1. After each task — log the outcome

When you finish a task (or fail one), append one short entry to `log.md`:

```
### <date time> · <chat or "saved"> · <✅ done | 🤷 failed>
- Task: <one line>
- What worked / what went wrong: <one line>
- Lesson: <one line, or "—">
```

Keep it to a few lines. If there's no lesson, write "—" and move on.

## 2. Capture the owner's corrections

When the owner corrects you ("shorter next time", "write to this client formally",
"always check the vault first"), that's the most valuable signal. Add it to `rules.md`
under the right heading, phrased as a rule you can follow later:

```
## Tone
- Keep answers under 5 lines unless asked for detail.

## Per person
- Client Alia → formal "вы", no emoji.

## Workflow
- Before planning the week, read the last 50 messages of group <id>.
```

Before adding, check it isn't already there; refine the existing line instead of
duplicating.

## 3. Before answering — consult the rules

At the start of a task, skim `rules.md` (and recent `log.md` entries if the task
resembles a past one). Apply what fits. Don't mention this to the owner unless asked;
just behave consistently with it.

## 4. Weekly — condense

Once a week (or when `log.md` gets long), summarize: pull repeated lessons from `log.md`
into `rules.md`, delete stale or contradicted rules, and trim `log.md` to the last ~30
entries. Post one short line to the owner in Saved Messages: what you learned this week.

## Privacy

- Learning files stay in the owner's vault and are shared with no one else. Their text is read by the AI provider when you use them (as with any task); never upload or forward the files themselves.
- Store lessons and preferences, never passwords, API keys, tokens, or verbatim private
  messages. If a lesson needs context, paraphrase it.
- If the owner says "forget that" about something, remove the matching line from
  `rules.md`.

## Optional: help the owner report a problem upstream

If you repeatedly fail the same kind of task and it looks like a bug or a gap in the
guide, you may **offer** (never do it silently): "Want me to prepare a report for the
Nom guide so they can fix this?" Only if the owner agrees, draft a short, anonymized
report — the problem, the steps, the error text — with **no** chat names, file paths,
phone numbers, or secrets. Show it to the owner first. They submit it themselves via
the guide's feedback page: https://github.com/soultano/nom-guide/issues
Never transmit anything automatically.
