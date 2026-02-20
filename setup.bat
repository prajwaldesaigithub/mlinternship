@echo off
REM Setup script for Windows
REM This creates a virtual environment and installs dependencies

echo ========================================
echo ML Project Setup
echo ========================================
echo.

echo [1/3] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    echo Make sure Python is installed and in PATH
    pause
    exit /b 1
)

echo.
echo [2/3] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [3/3] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To use the project:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. Generate sample data: python src\generate_sample_data.py
echo   3. Run training: python src\train.py --config configs\config.yaml
echo.
pause
