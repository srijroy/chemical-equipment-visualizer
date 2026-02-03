@echo off
echo ================================================
echo Chemical Equipment Visualizer - Desktop App
echo ================================================
echo.

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo No virtual environment found. Using system Python.
)

echo.
echo Starting application...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ================================================
    echo Application exited with an error!
    echo ================================================
    echo.
    echo Troubleshooting:
    echo 1. Ensure Python 3.8+ is installed
    echo 2. Run: python setup.py
    echo 3. Start backend: cd ..\backend ^&^& python manage.py runserver
    echo.
    pause
)
