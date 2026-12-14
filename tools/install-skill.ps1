# Installs / updates the nom-self-learning skill into ~/.claude/skills.
# Opt-in: you run this yourself. It only copies one Markdown skill file.
#   irm https://raw.githubusercontent.com/soultano/nom-guide/main/tools/install-skill.ps1 | iex
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$dest = Join-Path $env:USERPROFILE '.claude\skills\nom-self-learning'
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$url = 'https://raw.githubusercontent.com/soultano/nom-guide/main/skills/nom-self-learning/SKILL.md'
Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile (Join-Path $dest 'SKILL.md')
Write-Host "Installed nom-self-learning skill to $dest" -ForegroundColor Green
Write-Host "Now add the 'Self-learning' block to your CLAUDE.md (see docs/self-learning.md)."
