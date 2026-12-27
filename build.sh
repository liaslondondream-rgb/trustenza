#!/bin/sh
# Builds the two release files in the folder given (default: dist).
#   trustenza-plugin.zip   whole plugin, one folder at the top (Claude, ChatGPT)
#   scam-check-skill.zip   SKILL.md at the top (Gemini, Grok)
set -e
cd "$(dirname "$0")"
mkdir -p "${1:-dist}"
out=$(cd "${1:-dist}" && pwd)
tmp=$(mktemp -d)
mkdir "$tmp/trustenza"
cp -R .claude-plugin .codex-plugin assets skills README.md LICENSE "$tmp/trustenza/"
find "$tmp" -name __pycache__ -prune -exec rm -rf {} +
find "$tmp" -name .DS_Store -delete
rm -f "$out/trustenza-plugin.zip" "$out/scam-check-skill.zip"
(cd "$tmp" && zip -qrX "$out/trustenza-plugin.zip" trustenza)
cp LICENSE "$tmp/trustenza/skills/scam-check/"
(cd "$tmp/trustenza/skills/scam-check" && zip -qrX "$out/scam-check-skill.zip" .)
rm -rf "$tmp"
