#!/bin/zsh
# Cài numpy vào môi trường ảo dùng chung (một lần) cho split-speaker-turns.py / audio-envelope.py → in đường dẫn python
set -e
VIRTUAL_ENVIRONMENT=~/.cache/edit-video-by-style/podcast-venv
$VIRTUAL_ENVIRONMENT/bin/python -c "import numpy" 2>/dev/null || { python3 -m venv $VIRTUAL_ENVIRONMENT; $VIRTUAL_ENVIRONMENT/bin/pip install -q numpy >/dev/null 2>&1; }
echo $VIRTUAL_ENVIRONMENT/bin/python
