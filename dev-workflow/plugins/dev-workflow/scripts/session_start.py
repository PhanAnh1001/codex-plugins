"""Gated Codex SessionStart context; malformed input never blocks startup."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from dw_config import ConfigError, find_config, load_config

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
MAX_INPUT_BYTES = 65536


def startup_context(payload: object) -> str:
    if not isinstance(payload, dict):
        return ""
    cwd = payload.get("cwd")
    if not isinstance(cwd, str) or not cwd:
        return ""
    config_path = find_config(Path(cwd))
    if config_path is None:
        return ""
    try:
        load_config(config_path)
    except (ConfigError, OSError) as exc:
        return f"dev-workflow config unavailable: {exc}. Fix the config before using its settings."
    skill_path = PLUGIN_ROOT / "skills/dev-triage/SKILL.md"
    return (
        f"This repository uses dev-workflow (config: {config_path}).\n"
        f"Set DEV_WORKFLOW_ROOT={json.dumps(str(PLUGIN_ROOT))} for helper commands.\n"
        f"Before code/docs changes, read and apply the startup skill at {skill_path}.\n"
        "Direct Jira requests use jira-workflow, closeout uses session-closeout, and trace checks "
        "use trace-check instead. Read those sibling SKILL.md files under the same skills directory.\n"
        "Finish work with session-closeout. Jira tools are optional and not bundled.\n\n"
        + skill_path.read_text(encoding="utf-8")
    )


def main() -> int:
    try:
        raw = sys.stdin.read(MAX_INPUT_BYTES + 1)
        if len(raw) > MAX_INPUT_BYTES:
            return 0
        context = startup_context(json.loads(raw))
        if context:
            print(context)
    except (ValueError, OSError, TypeError):
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
