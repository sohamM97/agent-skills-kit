"""Supply a screenshot cutoff to Codex for screenshot-related prompts."""

import json
import re
import sys
import time


def main():
    submitted_at = int(time.time())
    try:
        payload = json.load(sys.stdin)
    except (ValueError, OSError):
        return
    prompt = payload.get("prompt") if isinstance(payload, dict) else None
    if isinstance(prompt, str) and re.search(
        r"screenshot|look at (this|the|that|my)", prompt, re.IGNORECASE
    ):
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": f"[message-submitted-at-epoch: {submitted_at}]",
            },
        }))


if __name__ == "__main__":
    main()
