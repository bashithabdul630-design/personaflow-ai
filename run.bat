@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
TITLE PersonaFlow AI - Connected Platform Launcher
COLOR 0A

echo ============================================================
echo      🚀 Starting PersonaFlow AI Connected Platform
echo ============================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.9+ from https://python.org
    pause
    exit /b
)

:: Check and install required packages if missing
echo [*] Checking and verifying dependencies...
python -c "import streamlit, requests, dotenv, fastapi, uvicorn" >nul 2>&1
if %errorlevel% neq 0 (
    echo [*] Installing required packages (fastapi, uvicorn, streamlit, requests, python-dotenv)...
    pip install fastapi uvicorn streamlit requests python-dotenv
)

echo.
echo [*] Launching PersonaFlow Connected Environment:
echo     - Backend API:        http://localhost:5000/docs
echo     - Frontend Studio:    http://localhost:3000
echo     - Streamlit App:      http://localhost:8501
echo.

python run_unified.py

pause
