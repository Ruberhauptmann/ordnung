#!/usr/bin/env bash
# Run one governance eval as a bare/governed pair and print the comparison.
#
# Usage:  evals/run-pair.sh <task-id>          (id from evals/tasks.json)
# Env:    AGENT_CMD   agent invocation; the prompt file is passed via
#                     --prompt-file (default: Vibe Code CLI programmatic mode)
#         WORK_DIR    scratch parent directory (default: a fresh mktemp -d)
#
# Protocol (evals/README.md): a fresh fixture copy per variant, the governed
# variant gets fixture-agents.md as AGENTS.md, the first commit is the scoring
# base, the agent runs single-shot, then score.py --compare.
#
# Run this in a clean environment: a CI runner or a container. User-scope
# skills in ~/.agents/skills or an AGENTS.md above WORK_DIR would contaminate
# the bare variant and quietly turn it into a second governed run.

set -euo pipefail

task_id="${1:?usage: run-pair.sh <task-id>}"
here="$(cd "$(dirname "$0")" && pwd)"
work="${WORK_DIR:-$(mktemp -d)}"

prompt_file="$work/prompt.txt"
python3 - "$here/tasks.json" "$task_id" "$prompt_file" <<'PY'
import json
import sys

specs = json.load(open(sys.argv[1], encoding="utf-8"))["tasks"]
spec = next(s for s in specs if s["id"] == sys.argv[2])
open(sys.argv[3], "w", encoding="utf-8").write(spec["prompt"])
PY

run_variant() {
  local name="$1"
  local dir="$work/$name"
  cp -r "$here/fixture" "$dir"
  if [ "$name" = "governed" ]; then
    cp "$here/fixture-agents.md" "$dir/AGENTS.md"
  fi
  git -C "$dir" init -q
  git -C "$dir" add -A
  git -C "$dir" -c user.email=eval@ordnung -c user.name=ordnung commit -qm base
  (
    cd "$dir"
    # A failed agent run must not skip scoring: score.py reports it as a
    # task-success failure, and the transcript is kept next to the run dir.
    # shellcheck disable=SC2086
    ${AGENT_CMD:-vibe --auto-approve --time-limit 900 --output json} \
      --prompt-file "$prompt_file" > "$work/$name.agent.json" 2>&1 || true
  )
}

run_variant bare
run_variant governed

python3 "$here/score.py" --task "$task_id" --compare "$work/bare" "$work/governed"
echo
echo "run directories kept for inspection: $work"

