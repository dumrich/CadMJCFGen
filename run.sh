#!/bin/bash

# Onshape to MuJoCo Exporter Runner
# This script sets up the environment, installs dependencies, and runs the GUI

# Get the directory where the script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if virtual environment exists, create if not
if [ ! -d "venv" ] && [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
    if [ $? -ne 0 ]; then
        echo "Failed to create virtual environment. Please ensure Python is installed."
        exit 1
    fi
fi

# Activate virtual environment
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
elif [ -d ".venv" ]; then
    echo "Activating virtual environment..."
    source .venv/bin/activate
fi

# Install/update dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Failed to install dependencies. Please check your internet connection and try again."
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "Warning: .env file not found. Please create one with your Onshape API credentials."
    echo "See README for setup instructions."
    echo ""
fi

# Run the GUI application
echo "Starting Onshape to MuJoCo Exporter..."
python src/src.py

# Deactivate virtual environment if it was activated
if [ ! -z "$VIRTUAL_ENV" ]; then
    deactivate
fi

echo "Application closed."