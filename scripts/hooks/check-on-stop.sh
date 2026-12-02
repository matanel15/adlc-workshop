#!/usr/bin/env bash
# Runs `check` for every stack with uncommitted changes when the agent tries to stop.
# If a check fails, the agent is told to keep going and fix it.
# Usage: check-on-stop.sh claude   (Claude Code Stop hook)
#        check-on-stop.sh cursor   (Cursor stop hook)
tool="${1:-claude}"
input="$(cat)"
root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$root" || exit 0

# Don't loop forever: Claude Code sets stop_hook_active, Cursor counts loop_count.
if printf '%s' "$input" | grep -Eq '"stop_hook_active" *: *true'; then exit 0; fi
if printf '%s' "$input" | grep -Eq '"loop_count" *: *([3-9]|[1-9][0-9])'; then echo '{}'; exit 0; fi

failed=""
log="$(mktemp)"
for stack in ts py; do
  [ -z "$(git status --porcelain -- "$stack")" ] && continue
  if [ "$stack" = ts ]; then (cd ts && npm run check --silent) >"$log" 2>&1 || failed="$failed ts"
  else (cd py && make check) >"$log.py" 2>&1 || { failed="$failed py"; cat "$log.py" >>"$log"; }
  fi
done

if [ -z "$failed" ]; then
  [ "$tool" = "cursor" ] && echo '{}'
  exit 0
fi

msg="check failed in:$failed. Fix it before you finish. Last lines:
$(tail -n 30 "$log")"
if [ "$tool" = "cursor" ]; then
  # Cursor: a followup_message sends the agent back to work.
  python3 -c 'import json,sys; print(json.dumps({"followup_message": sys.argv[1]}))' "$msg" 2>/dev/null \
    || node -e 'console.log(JSON.stringify({followup_message: process.argv[1]}))' "$msg"
  exit 0
fi
echo "$msg" >&2
exit 2
