@echo off
echo Video to Frames Extractor
echo ========================
echo.
echo Checking for FFmpeg...
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo FFmpeg is not installed or not in PATH
    echo.
    echo Please install FFmpeg:
    echo 1. Download from https://ffmpeg.org/download.html
    echo 2. Extract to C:\ffmpeg
    echo 3. Add C:\ffmpeg\bin to your system PATH
    echo 4. Restart this command prompt
    echo.
    pause
    exit /b 1
)

echo FFmpeg found! Running frame extraction...
echo.
python video_to_frames.py
echo.
echo Process completed! Check for frames.zip in this folder.
pause
