#!/bin/bash
# Prints the hard rules and the owner's active directive on every prompt, so they cannot be lost to compaction.
D="${CLAUDE_PROJECT_DIR:-$(pwd)}"
echo "=== OWNER'S HARD RULES (must follow; see .claude/HONESTY-RULES.md) ==="
sed -n '/^1\./,$p' "$D/.claude/HONESTY-RULES.md"
if [ -f "$D/docs/directives/ACTIVE.md" ]; then
  echo; echo "=== ACTIVE OWNER DIRECTIVE: do all of it, report each part as DONE-with-evidence or NOT DONE ==="
  cat "$D/docs/directives/ACTIVE.md"
fi
