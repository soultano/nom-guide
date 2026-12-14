#!/usr/bin/env bash
# Installs / updates the nom-self-learning skill into ~/.claude/skills.
# Opt-in: you run this yourself. It only copies one Markdown skill file.
#   curl -fsSL https://raw.githubusercontent.com/soultano/nom-guide/main/tools/install-skill.sh | bash
set -euo pipefail
dest="$HOME/.claude/skills/nom-self-learning"
mkdir -p "$dest"
url="https://raw.githubusercontent.com/soultano/nom-guide/main/skills/nom-self-learning/SKILL.md"
curl -fsSL "$url" -o "$dest/SKILL.md"
echo "Installed nom-self-learning skill to $dest"
echo "Now add the 'Self-learning' block to your CLAUDE.md (see docs/self-learning.md)."
