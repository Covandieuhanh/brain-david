#!/bin/zsh
# Cài numpy vào venv dùng chung (một lần) cho split-speaker-turns.py / audio-envelope.py → in đường dẫn python
set -e
VENV=~/.cache/edit-video-by-style/podcast-venv
$VENV/bin/python -c "import numpy" 2>/dev/null || { python3 -m venv $VENV; $VENV/bin/pip install -q numpy >/dev/null 2>&1; }
echo $VENV/bin/python
