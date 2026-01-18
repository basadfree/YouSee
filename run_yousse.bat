@echo off
REM YouSee - YouTube Downloader Launcher
REM This script ensures all dependencies are installed and runs YouSee

echo.
echo ========================================
echo    YouSee - YouTube Downloader
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org
    pause
    exit /b 1
)

echo Checking dependencies...

REM Install yt-dlp if not present
python -c "import yt_dlp" >nul 2>&1
if errorlevel 1 (
    echo Installing yt-dlp...
    pip install yt-dlp
)

REM Install ffmpeg check (yt-dlp will warn if missing)
where ffmpeg >nul 2>&1
if errorlevel 1 (
    echo.
    echo Warning: FFmpeg is not installed
    echo FFmpeg is required for audio extraction and best quality downloads
    echo Download from: https://www.ffmpeg.org/download.html
    echo.
    pause
)

echo.
echo Starting YouSee...
python YouSee.py

pause
