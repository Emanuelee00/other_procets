#!/usr/bin/env python3
import sys

def check_venv() -> int:
    """Return 0 if virtual environment is active, 1 if not."""
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print(f"Virtual environment active: {sys.prefix}")
        return 0
    else:
        print("No virtual environment active.")
        return 1


if __name__ == "__main__":
    sys.exit(check_venv())