# Video to Frames Extractor

A simple Python script that extracts all frames from a video file and creates a zip file containing all frames as PNG images.

## Features

- Extracts all frames from a video file using FFmpeg
- Saves frames as high-quality PNG images
- Creates a zip file containing all extracted frames
- No GUI - simple command-line interface
- Works with any video format supported by FFmpeg

## Prerequisites

1. **Python 3.6+** (uses only built-in modules)
2. **FFmpeg** - Download from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)

### Installing FFmpeg on Windows

1. Download FFmpeg from the official website
2. Extract the files to a folder (e.g., `C:\ffmpeg`)
3. Add the `bin` folder to your system PATH:
   - Open System Properties → Advanced → Environment Variables
   - Add `C:\ffmpeg\bin` to the PATH variable
4. Restart your command prompt/PowerShell

## Usage

1. Place your video file at the specified path in the script
2. Run the script:
   ```bash
   python video_to_frames.py
   ```

The script will:
1. Check if FFmpeg is available
2. Extract all frames from the video as PNG files
3. Create a zip file containing all frames
4. Save everything in the current directory

## Output

- `frames/` - Directory containing individual PNG frame files
- `frames.zip` - Zip file containing all extracted frames

## Customization

To use with a different video file, edit the `video_path` variable in the script:

```python
video_path = r"path\to\your\video.mp4"
```

You can also adjust the frame extraction rate by modifying the FFmpeg command in the `extract_frames` function.
