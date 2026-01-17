@echo off
:: Crypto Regime Intelligence Engine - Windows Startup Script

echo ========================================
echo Crypto Regime Intelligence Engine
echo ========================================
echo.

:: Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed. Please install Python 3.10+
    pause
    exit /b 1
)

:: Navigate to script directory
cd /d "%~dp0"

:: Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

:: Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

:: Install dependencies
echo Installing dependencies...
pip install --upgrade pip -q
pip install -r requirements.txt -q

:: Check for .env file
if not exist ".env" (
    echo No .env file found. Copying from .env.example...
    copy .env.example .env
    echo Please configure your .env file if needed.
)

:: Check for test flag
if "%1"=="--test" (
    echo Running tests...
    python -m pytest app\tests\ -v --tb=short
    pause
    exit /b 0
)

:: Start the server
echo.
echo Starting server...
echo API Documentation: http://localhost:8000/docs
echo Health Check: http://localhost:8000/health
echo.

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
