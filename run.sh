#!/bin/bash

# Define the virtual environment directory
VENV_DIR=".venv"

echo "🚀 Initializing Pathfinder AI..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed."
    echo "   Please install Python 3 from https://python.org"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
    
    # Activate and update pip
    source "$VENV_DIR/bin/activate"
    pip install --upgrade pip
else
    source "$VENV_DIR/bin/activate"
fi

# Install dependencies if requirements.txt exists
if [ -f "requirements.txt" ]; then
    echo "⬇️  Checking/Installing dependencies..."
    pip install -r requirements.txt > /dev/null
    # Install watchdog explicitly if not present to avoid Streamlit warnings
    pip install watchdog > /dev/null 2>&1
else
    echo "⚠️  Warning: requirements.txt not found."
fi

# Run the Streamlit app
echo "✨ Launching App..."
if command -v streamlit &> /dev/null; then
    streamlit run careerBot.py
else
    echo "❌ Error: Streamlit installation failed."
    exit 1
fi
