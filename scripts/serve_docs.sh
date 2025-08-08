#!/usr/bin/env bash
set -euo pipefail
python -m venv .venv-docs && source .venv-docs/bin/activate
pip install -r requirements-docs.txt
mkdocs serve -a 0.0.0.0:8001
