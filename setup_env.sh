#!/bin/bash
set -e

echo "================================================"
echo " FraudShield Setup (Linux / macOS)"
echo "================================================"
echo

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed."
    echo "Please install Python 3.11+ first:"
    echo "  macOS:         brew install python@3.11"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-venv python3-pip"
    exit 1
fi

PY_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "Python version detected: $PY_VERSION"
echo

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "[1/4] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment."
        echo "On Ubuntu/Debian, you may need: sudo apt install python3-venv"
        exit 1
    fi
else
    echo "[1/4] Virtual environment already exists, skipping creation."
fi

# Activate virtual environment
echo "[2/4] Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "[3/4] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: pip install failed. Check your internet connection."
    exit 1
fi

# Install Playwright browser
echo "[4/4] Installing headless Chromium for Playwright E2E tests..."
playwright install chromium || {
    echo "WARNING: Playwright browser install failed."
    echo "You can still build the project, but E2E tests will not run."
}

echo
echo "================================================"
echo " Setup complete!"
echo "================================================"
echo
echo "Virtual environment created at: venv/"
echo
echo "NEXT STEPS:"
echo
echo "  1. Copy .env.example to .env and add your GEMINI_API_KEY:"
echo "     cp .env.example .env"
echo
echo "  2. Activate venv (run this EVERY time you open a new terminal):"
echo "     source venv/bin/activate"
echo
echo "  3. Start the API server:"
echo "     python -m uvicorn api.main:app --reload --port 8000"
echo
echo "  4. In another terminal (activate venv first), start the dashboard:"
echo "     streamlit run dashboard/app.py"
echo
