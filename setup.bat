@echo off
echo ========================================
echo   SETUP SCRIPT - YOLO PROJECT
echo ========================================
echo.

echo [1/4] Checking Python installation...
python --version
if errorlevel 1 (
    echo.
    echo ERROR: Python not found!
    echo Please install Python first from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo.
echo [2/4] Upgrading pip...
python -m pip install --upgrade pip

echo.
echo [3/4] Installing dependencies...
echo This may take 5-15 minutes...
pip install -r requirements.txt

echo.
echo [4/4] Testing installation...
python test_installation.py

echo.
echo ========================================
echo   SETUP COMPLETED!
echo ========================================
echo.
echo Next steps:
echo 1. Download dataset from Roboflow Universe
echo 2. Extract to data/ folder
echo 3. Run: python train.py
echo 4. Run: python app.py
echo.
pause
