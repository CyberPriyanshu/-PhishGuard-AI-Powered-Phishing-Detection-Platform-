#!/bin/bash

# ========================================
# PhishGuard - Setup and Run Script (Linux/Mac)
# Educational Phishing Detection Platform
# ========================================

echo ""
echo "================================================================"
echo "          PHISHING DETECTION & AWARENESS WEBSITE"
echo "================================================================"
echo ""
echo "⚠️  WARNING: FOR EDUCATIONAL PURPOSES ONLY"
echo "This tool must be used responsibly and legally."
echo ""
echo "================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "✅ [1/4] Python detected..."
python3 --version
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "🔧 [2/4] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ ERROR: Failed to create virtual environment"
        exit 1
    fi
    echo "✅ Virtual environment created successfully"
else
    echo "✅ [2/4] Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Install dependencies
echo "📦 [3/4] Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ ERROR: Failed to install dependencies"
    exit 1
fi
echo "✅ Dependencies installed successfully"
echo ""

# Initialize database
if [ ! -f "phishing_detection.db" ]; then
    echo "🗄️  [4/4] Initializing database..."
    python init_db.py
    if [ $? -ne 0 ]; then
        echo "❌ ERROR: Failed to initialize database"
        exit 1
    fi
    echo "✅ Database initialized successfully"
else
    echo "✅ [4/4] Database already exists"
fi
echo ""

echo "================================================================"
echo "                   SETUP COMPLETE!"
echo "================================================================"
echo ""
echo "🚀 Starting PhishGuard application..."
echo ""
echo "🌐 Access the website at: http://localhost:5000"
echo ""
echo "⏹️  Press Ctrl+C to stop the server"
echo ""
echo "================================================================"
echo ""

# Run the application
python app.py
