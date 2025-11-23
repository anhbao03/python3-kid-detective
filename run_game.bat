@echo off
REM Simple script to run the Educational Game on Windows

echo ==================================
echo   Educational Game Launcher
echo ==================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.8+
    echo Download from: https://www.python.org/
    pause
    exit /b 1
)

echo Using Python:
python --version
echo.

REM Check if main.py exists
if not exist "main.py" (
    echo Error: main.py not found in current directory
    pause
    exit /b 1
)

REM Check if config.json exists
if not exist "config.json" (
    echo Warning: config.json not found
    echo Creating example config...
    (
        echo {
        echo   "questions": [
        echo     {
        echo       "type": "shape",
        echo       "image": "images/circle.png",
        echo       "answers": ["Square", "Triangle", "Circle"],
        echo       "correct": "Circle"
        echo     }
        echo   ]
        echo }
    ) > config.json
    echo Done: Created basic config.json
)

REM Check if images directory exists
if not exist "images" (
    echo Warning: images\ directory not found. Creating...
    mkdir images
)

REM Check if sounds directory exists
if not exist "sounds" (
    echo Warning: sounds\ directory not found. Creating...
    mkdir sounds
)

REM Check if assets need to be created
if not exist "images\circle.png" (
    echo.
    echo Warning: Example assets not found
    set /p response="Would you like to create them? (y/n): "
    if /i "%response%"=="y" (
        echo Creating example assets...
        python create_example_assets.py
    )
)

echo.
echo Starting Educational Game...
echo.

REM Run the game
python main.py

echo.
echo Game closed. Thanks for playing!
pause
