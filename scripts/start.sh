#!/usr/bin/env bash
set -e

# ===============================
# Bootstrap project for Python
# ===============================

SCRIPT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

VENV_PATH="$SCRIPT_ROOT/.venv"
PYTHON_BIN="python3"
VENV_PYTHON="$VENV_PATH/bin/python"
VENV_PIP="$VENV_PATH/bin/pip"
VENV_STREAMLIT="$VENV_PATH/bin/streamlit"

REQ_CORE="$SCRIPT_ROOT/requirements.txt"
REQ_UI="$SCRIPT_ROOT/requirements-ui.txt"

# -------------------------------
# Functions
# -------------------------------

python_installed() {
    command -v $PYTHON_BIN >/dev/null 2>&1
}

install_python() {
    echo "Python not found."

    if command -v apt >/dev/null 2>&1; then
        sudo apt update && sudo apt install -y python3 python3-venv python3-pip
    elif command -v dnf >/dev/null 2>&1; then
        sudo dnf install -y python3 python3-venv python3-pip
    elif command -v pacman >/dev/null 2>&1; then
        sudo pacman -S python python-venv python-pip
    else
        echo "Package manager not supported."
        exit 1
    fi
}

create_venv() {
    echo "Creating a virtual environment..."
    $PYTHON_BIN -m venv "$VENV_PATH"
}

install_requirements() {
    local install_ui=$1

    echo "Installing basic dependencies...."
    "$VENV_PIP" install -r "$REQ_CORE"

    if [[ "$install_ui" == "true" && -f "$REQ_UI" ]]; then
        echo "Installing graphical interface dependencies..."
        "$VENV_PIP" install -r "$REQ_UI"
    fi
}

run_generator() {
    echo "Running generator..."
    "$VENV_PYTHON" "$SCRIPT_ROOT/../infrastructure/start.py"
}

run_ui() {
    echo "Running graphical interface..."
    "$VENV_STREAMLIT" run "$SCRIPT_ROOT/../presentation/app.py"
}

# -------------------------------
# Main flow
# -------------------------------

if ! python_installed; then
    install_python
fi

if [[ ! -d "$VENV_PATH" ]]; then
    echo "First execution detected."
    create_venv

    echo "Do you want to run:"
    echo "1 - Graphical interface"
    echo "2 - Generator only"
    read -p "Choose (1 or 2):" choice

    if [[ "$choice" == "1" ]]; then
        install_requirements true
        run_ui
    else
        install_requirements false
        run_generator
    fi
else
    echo "Existing virtual environment."

    if [[ -f "$VENV_STREAMLIT" ]]; then
        run_ui
    else
        run_generator
    fi
fi
