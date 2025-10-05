#!/bin/bash

# Quick run script for Chrome Profile Selenium
echo "🚀 Starting Chrome with your existing profile..."

# Check if virtual environment exists
if [ -d "selenium_env" ]; then
    echo "📦 Activating virtual environment..."
    source selenium_env/bin/activate
else
    echo "⚠️  Virtual environment not found. Run ./setup.sh first!"
    exit 1
fi

# Check if Chrome is running
if pgrep -x "Google Chrome" > /dev/null; then
    echo "⚠️  Chrome is currently running. Closing it now..."
    pkill -9 "Google Chrome"
    sleep 3
    echo "✅ Chrome closed."
fi

# Run the main script
echo "🎯 Launching main script..."
python3 main.py
