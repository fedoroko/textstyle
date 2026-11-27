"""SessionStart hook: adds the textstyle core rules to the session context.

Claude Code and Codex both document hookSpecificOutput.additionalContext for SessionStart.
"""
import json
from pathlib import Path

core = (Path(__file__).resolve().parent / "core.md").read_text(encoding="utf-8")
print(json.dumps({
    "hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": core,
    }
}, ensure_ascii=False))
