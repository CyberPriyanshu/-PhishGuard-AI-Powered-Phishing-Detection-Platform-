@echo off
REM ========================================
REM PhishGuard - Setup and Run Script
REM Educational Phishing Detection Platform
REM ========================================

echo.
echo ================================================================
echo           PHISHING DETECTION ^& AWARENESS WEBSITE
echo ================================================================
echo.
echo WARNING: FOR EDUCATIONAL PURPOSES ONLY
echo This tool must be used responsibly and legally.
echo.
echo ================================================================
echo.

REM Check if Python is installed
py --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/4] Python detected...
py --version
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo [2/4] Creating virtual environment...
    py -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully
) else (
    echo [2/4] Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo WARNING: Virtual environment activation script not found
    echo Proceeding without virtual environment...
)
echo.

REM Install dependencies
echo [3/4] Installing dependencies...
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully
echo.

REM Create necessary directories
if not exist "ml_model" mkdir ml_model
echo.

REM Initialize database
if not exist "phishing_detection.db" (
    echo [4/4] Initializing database...
    py init_db.py
    if errorlevel 1 (
        echo ERROR: Failed to initialize database
        pause
        exit /b 1
    )
    echo Database initialized successfully
) else (
    echo [4/4] Database already exists
)
echo.

echo ================================================================
echo                    SETUP COMPLETE!
echo ================================================================
echo.
echo Starting PhishGuard application...
echo.
echo Access the website at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
echo ================================================================
echo.

REM Run the application
py app.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Please check the error messages above
    pause
    exit /b 1
)

pause
