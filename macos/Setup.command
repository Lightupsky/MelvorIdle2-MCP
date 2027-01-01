#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PATH="/opt/homebrew/bin:/usr/local/share/dotnet:$HOME/.local/bin:$HOME/.dotnet:$PATH"
if ! command -v dotnet >/dev/null; then
  echo "Install .NET 10 SDK for macOS Arm64 first." >&2
  exit 1
fi
if command -v uv >/dev/null; then
  if [[ ! -x .venv/bin/python ]]; then uv venv --python 3.12 .venv; fi
  uv pip install --python .venv/bin/python -r requirements.txt
else
  python3 -c 'import sys; assert sys.version_info >= (3, 12), "Python 3.12+ or uv required"'
  if [[ ! -x .venv/bin/python ]]; then python3 -m venv .venv; fi
  .venv/bin/python -m pip install -r requirements.txt
fi
exec .venv/bin/python -m melvor2_mcp.macos --setup
