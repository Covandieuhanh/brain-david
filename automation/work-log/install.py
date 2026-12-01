#!/usr/bin/env python3
"""Cài các điểm ghi nhật ký vào cấu hình Claude Code hoặc Codex đã được David chọn."""
import argparse
import json
import os
from pathlib import Path
import shlex
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import record


def install(app, config, store=None, only_if_installed=False):
    script = Path(record.__file__).resolve()
    settings = json.loads(config.read_text(encoding="utf-8")) if config.exists() else {}
    hooks = settings.get("hooks", {})
    start = hooks.get("SessionStart", [])
    if only_if_installed and not any(
        "/automation/sync.sh" in item.get("command", "")
        and str(record.REPO) in item.get("command", "")
        for group in start for item in group.get("hooks", [])
    ):
        return False
    command = [sys.executable, "-I", str(script), "hook", app]
    if store is not None:
        selected = store.expanduser().resolve()
        os.environ["WORK_LOG_DIRECTORY"] = str(selected)
        record.store_root()
        command = ["env", f"WORK_LOG_DIRECTORY={selected}", *command]
    command_text = shlex.join(command)
    marker = f"/work-log/record.py hook {app}"
    updated = False
    for event in record.HOOKS[app]:
        groups = hooks.setdefault(event, [])
        matches = [handler for group in groups for handler in group.get("hooks", [])
                   if marker in handler.get("command", "").replace("'", "").replace('"', "")]
        if not matches:
            groups.append({"hooks": [{"type": "command", "command": command_text, "timeout": 30}]})
            updated = True
        elif not only_if_installed:
            for item in matches:
                if item["command"] != command_text:
                    item["command"] = command_text
                    updated = True
    if not updated:
        return False
    settings["hooks"] = hooks
    config.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=config.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            json.dump(settings, file, ensure_ascii=False, indent=2)
            file.write("\n")
            file.flush()
            os.replace(temporary, config)
        finally:
            temporary.unlink(missing_ok=True)
    return True


def main():
    if os.environ.get("BRAIN_TEST_SANDBOX") == "1":   # lượt thử AI: không can thiệp vào cấu hình máy thật
        print("Bỏ qua: đang trong lượt thử AI (BRAIN_TEST_SANDBOX=1)."); return 0
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("application", choices=record.HOOKS)
    cli.add_argument("--config", type=Path)
    cli.add_argument("--store", type=Path)
    cli.add_argument("--if-brain-installed", dest="if_brain_installed", action="store_true")
    options = cli.parse_args()
    if options.application == "claude-code":
        home = Path(os.environ.get("CLAUDE_CONFIG_DIR", str(Path.home() / ".claude")))
        default = home / "settings.json"
    else:
        home = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex")))
        default = home / "hooks.json"
    if install(options.application, options.config or default, options.store, options.if_brain_installed):
        print(f"Đã cài điểm ghi nhật ký cho {options.application}.")


if __name__ == "__main__":
    main()
