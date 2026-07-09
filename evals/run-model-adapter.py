#!/usr/bin/env python3
"""Run an adopter-supplied model eval command; never required for public validation."""

import os
import shlex
import subprocess

command = os.environ.get("PATHWAY_MODEL_EVAL_COMMAND")
if not command:
    print("Set PATHWAY_MODEL_EVAL_COMMAND to run an optional model evaluation.")
    raise SystemExit(2)
raise SystemExit(subprocess.call(shlex.split(command)))
