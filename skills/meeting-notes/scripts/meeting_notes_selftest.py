#!/usr/bin/env python3
"""Самопроверка навыка без отдельного CLI-скрипта."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _selftest import run_self_test

if __name__ == "__main__":
    sys.exit(run_self_test(__file__))
