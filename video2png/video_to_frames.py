#!/usr/bin/env python3
"""
Video to Frames Extractor
Extracts all frames from a video file and creates a zip file with all frames as PNG images.
"""

import os
import subprocess
import zipfile
import sys
from pathlib import Path

def check_ffmpeg():
    """Check if FFmpeg is installed and available."""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        print("✓ FFmpeg is installed and available")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ FFmpeg is not installed or not in PATH")
        print("Please install FFmpeg from https://ffmpeg.org/download.html")
        return False

def extract_frames(video_path, output_dir="frames"):
    """Extract all frames from video using FFmpeg."""
    if not os.path.exists(video_path):
        print(f"✗ Video file not found: {video_path}")
        return False
    
    # Create frames directory
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"📹 Extracting frames from: {video_path}")
    print(f"📁 Output directory: {output_dir}")
    
    # FFmpeg command to extract all frames as PNG
    cmd = [
        'ffmpeg',
        '-i', video_path,
        '-vf', 'fps=30',  # Extract at 30fps (adjust if needed)
        f'{output_dir}/frame_%05d.png',
        '-y'  # Overwrite output files
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print("✓ Frame extraction completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error extracting frames: {e}")
        print(f"FFmpeg stderr: {e.stderr}")
        return False

def create_zip(frames_dir="frames", zip_filename="frames.zip"):
    """Create a zip file containing all extracted frames."""
    if not os.path.exists(frames_dir):
        print(f"✗ Frames directory not found: {frames_dir}")
        return False
    
    print(f"📦 Creating zip file: {zip_filename}")
    
    try:
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zf:
            frame_files = [f for f in os.listdir(frames_dir) if f.endswith('.png')]
            
            if not frame_files:
                print("✗ No PNG frames found in the frames directory")
                return False
            
            for frame_file in sorted(frame_files):
                frame_path = os.path.join(frames_dir, frame_file)
                zf.write(frame_path, frame_file)
            
            print(f"✓ Zip file created successfully with {len(frame_files)} frames")
            return True
            
    except Exception as e:
        print(f"✗ Error creating zip file: {e}")
        return False

def main():
    """Main function to extract frames and create zip."""
    # Video file path
    video_path = r"C:\Users\basavk\Downloads\WhatsApp Video 2025-09-19 at 11.15.29 PM.mp4"
    
    print("🎬 Video to Frames Extractor")
    print("=" * 40)
    
    # Check if FFmpeg is available
    if not check_ffmpeg():
        return
    
    # Extract frames
    if not extract_frames(video_path):
        return
    
    # Create zip file
    if not create_zip():
        return
    
    print("\n🎉 Process completed successfully!")
    print("📁 Check the current directory for 'frames.zip'")
    print("📁 Individual frames are in the 'frames' folder")

if __name__ == "__main__":
    main()
