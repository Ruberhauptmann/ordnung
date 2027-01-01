#!/usr/bin/env bash
# Sync ordnung's skills into the user-scope skill directory.
#
# Usage:  scripts/sync-skills.sh [target-dir]
#         default target: ~/.agents/skills
#
# The source of truth is this repo. Each same-named skill in the target is
# replaced wholesale; other skills in the target are left untouched. Run this
# after pulling changes to ordnung, or add it to your post-pull routine.
#
# Zero-drift alternative on your own machines: symlink instead of copying,
#   ln -sfn /path/to/ordnung/skills/<name> ~/.agents/skills/<name>
# and skip this script entirely. Copies still win for project scope
# (.agents/skills/ in a repo), where a pinned version is the point.

set -euo pipefail

here="$(cd "$(dirname "$0")/.." && pwd)"
target="${1:-$HOME/.agents/skills}"
mkdir -p "$target"

for skill in "$here"/skills/*/; do
  name="$(basename "$skill")"
  rm -rf "$target/$name"
  cp -r "$skill" "$target/$name"
  echo "synced: $name"
done

echo "target: $target"

