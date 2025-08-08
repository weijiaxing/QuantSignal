#!/usr/bin/env bash
set -e
export PYTHONPATH=.
python -m apps.worker.main
