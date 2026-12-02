#!/usr/bin/env bash
# Blocks the agent from touching .env files.
# Usage: block-env.sh claude   (Claude Code PreToolUse hook)
#        block-env.sh cursor   (Cursor beforeReadFile / beforeShellExecution hook)
# The hook input arrives as JSON on stdin. We only look for a ".env" path in it,
# so this needs no jq or Python.
tool="${1:-claude}"
input="$(cat)"

if printf '%s' "$input" | grep -Eq '(^|[/" '"'"'=])\.env([" '"'"';&|]|$)'; then
  reason="Blocked by hook: .env files hold secrets and are off limits (AGENTS.md rule 3)."
  if [ "$tool" = "cursor" ]; then
    printf '{"permission":"deny","user_message":"%s","agent_message":"%s"}\n' "$reason" "$reason"
    exit 0
  fi
  echo "$reason" >&2
  exit 2
fi

[ "$tool" = "cursor" ] && echo '{"permission":"allow"}'
exit 0
