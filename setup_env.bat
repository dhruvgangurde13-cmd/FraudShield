@echo off
setlocal

echo ================================================
echo  FraudShield Setup (Windows)
echo ================================================
echo.

REM Check Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.11+ from python.org
    echo and check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv\" (
    echo [1/4] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment.
        pause
        exit /b 1
    )
) else (
    echo [1/4] Virtual environment already exists, skipping creation.
)

REM Activate virtual environment
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo [3/4] Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: pip install failed. Check your internet connection.
    pause
    exit /b 1
)

REM Install Playwright browser
echo [4/4] Installing headless Chromium for Playwright E2E tests...
playwright install chromium
if errorlevel 1 (
    echo WARNING: Playwright browser install failed.
    echo You can still build the project, but E2E tests will not run.
)

echo.
echo ================================================
echo  Setup complete!
echo ================================================
echo.
echo Virtual environment created at: venv\
echo.
echo NEXT STEPS:
echo.
echo   1. Copy .env.example to .env and add your GEMINI_API_KEY
echo      copy .env.example .env
echo.
echo   2. Activate venv (run this EVERY time you open a new terminal):
echo      venv\Scripts\activate
echo.
echo   3. Start the API server:
echo      python -m uvicorn api.main:app --reload --port 8000
echo.
echo   4. In another terminal (activate venv first), start the dashboard:
echo      streamlit run dashboard\app.py
echo.
pause
