#!/usr/bin/env bash
set -e
export PYTHONPATH=.
uvicorn apps.api.main:app --reload --port 8000
