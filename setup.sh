#!/bin/bash

# Chrome Profile Selenium Setup Script for macOS
# This script will install all dependencies and prepare the environment

echo "🚀 Setting up Chrome Profile Selenium Environment..."
echo "=================================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first:"
    echo "   Visit: https://www.python.org/downloads/"
    echo "   Or use: brew install python3"
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not available. Installing pip..."
    python3 -m ensurepip --upgrade
fi

echo "✅ pip3 found: $(pip3 --version)"

# Create virtual environment (optional but recommended)
echo "📦 Creating virtual environment..."
python3 -m venv selenium_env

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source selenium_env/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📥 Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "🎉 Setup Complete!"
echo "=================================================="
echo ""
echo "To run the script:"
echo "1. Activate the virtual environment: source selenium_env/bin/activate"
echo "2. Run the script: python3 main.py"
echo ""
echo "Or simply run: ./run.sh"
echo ""
echo "⚠️  IMPORTANT: Make sure Chrome is completely closed before running the script!"
echo ""
