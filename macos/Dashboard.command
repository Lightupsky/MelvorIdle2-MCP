#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
exec .venv/bin/python -m melvor2_mcp.dashboard --open
