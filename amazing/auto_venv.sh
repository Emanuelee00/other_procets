#!/usr/bin/env bash

# Name of the venv folder
VENV_DIR="venv"

# Check if venv exists, create if missing
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
    echo "Virtual environment created."
fi

# Activate the venv
echo "Activating virtual environment..."
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

# Upgrade pip and install requirements if needed
echo "Upgrading pip..."
pip install --upgrade pip

REQS="requirements.txt"
if [ -f "$REQS" ]; then
    echo "Installing dependencies from $REQS..."
    pip install -r "$REQS"
else
    echo "No requirements.txt found, skipping installation."
fi

echo "Virtual environment ready."