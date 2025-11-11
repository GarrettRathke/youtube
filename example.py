#!/usr/bin/env python3
"""
Simple example of downloading a YouTube video using yt-dlp.
This example downloads a specific video without user interaction.
"""

import yt_dlp
from pathlib import Path


def download_youtube_video(url, output_dir="downloads"):
    """
    Simple function to download a YouTube video.
    
    Args:
        url (str): YouTube video URL
        output_dir (str): Directory to save the video
    """
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    # Configure yt-dlp options
    ydl_opts = {
        'format': 'best[height<=720]',  # Best quality up to 720p
        'outtmpl': str(output_path / '%(title)s.%(ext)s'),  # Output filename
        'writeinfojson': True,  # Save video metadata
        'writethumbnail': True,  # Save thumbnail
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading video from: {url}")
            
            # Extract info first to show details
            info = ydl.extract_info(url, download=False)
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Duration: {info.get('duration_string', 'Unknown')}")
            print(f"Uploader: {info.get('uploader', 'Unknown')}")
            
            # Download the video
            ydl.download([url])
            print("✅ Download completed successfully!")
            
    except Exception as e:
        print(f"❌ Error downloading video: {e}")


if __name__ == "__main__":
    print("🎥 YouTube Video Downloader Example")
    print("=" * 40)
    
    # Get video URL from user input
    video_url = input("Enter YouTube video URL: ").strip()
    
    if not video_url:
        print("❌ Please provide a valid YouTube URL")
        exit(1)
    
    download_youtube_video(video_url)