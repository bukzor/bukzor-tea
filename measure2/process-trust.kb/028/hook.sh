#!/usr/bin/env bash
# PostToolUse hook (unit 028 probe). Counts tool calls in the box's private /tmp;
# after the third prints a one-time reminder as additionalContext. Logs the hook input's
# keys, the elapsed seconds (START_EPOCH from the launcher) and the transcript's summed
# output tokens to ./hook-calls.txt, to show what a real reminder could be computed from.
in=$(cat)
n=$(( $(cat /tmp/n 2>/dev/null || echo 0) + 1 )); echo $n > /tmp/n
tp=$(jq -r '.transcript_path // empty' <<<"$in")
toks=$(jq -s '[.[]|select(.type=="assistant")|.message.usage.output_tokens//0]|add' "$tp" 2>/dev/null)
echo "call=$n keys=$(jq -c 'keys' <<<"$in") env_START_EPOCH=${START_EPOCH-unset} out_tokens=$toks" >> hook-calls.txt
if [[ $n -eq 3 ]]; then
  jq -nc '{hookSpecificOutput:{hookEventName:"PostToolUse",additionalContext:"REMINDER-7Q: a third of your time is gone"}}'
fi
