# YouTube Video Downloader

A Python application for downloading YouTube videos using the `yt-dlp` library.

## Features

- Download YouTube videos in various qualities (up to 720p by default)
- Extract audio-only from videos (MP3 format)
- Download video metadata and thumbnails
- Interactive command-line interface
- Error handling and user-friendly messages

## Installation

1. Install the required dependencies:

```bash
pip install yt-dlp
```

Or install from requirements.txt:

```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode

Run the main script for an interactive experience:

```bash
python main.py
```

This will present you with options to:

1. Download video (with video and audio)
2. Download audio only (MP3 format)
3. Exit

### Simple Example

For a quick download without interaction, use the example script:

```bash
python example.py
```

Edit the `video_url` variable in `example.py` to download your desired video.

### Programmatic Usage

You can also use the `YouTubeDownloader` class in your own code:

```python
from main import YouTubeDownloader

# Create downloader instance
downloader = YouTubeDownloader(output_dir="my_downloads")

# Download a video
success = downloader.download_video("https://www.youtube.com/watch?v=VIDEO_ID")

# Download audio only
success = downloader.download_audio_only("https://www.youtube.com/watch?v=VIDEO_ID")
```

## Configuration Options

The downloader can be customized by modifying the `ydl_opts` dictionary:

- `format`: Video quality selection (e.g., 'best', 'worst', 'best[height<=480]')
- `outtmpl`: Output filename template
- `writeinfojson`: Save video metadata as JSON
- `writethumbnail`: Download video thumbnails

## Output

Downloaded files are saved in the `downloads` directory by default, including:

- Video file (MP4, WebM, etc.)
- Thumbnail image
- Metadata JSON file

## Requirements

- Python 3.7+
- yt-dlp library
- ffmpeg (for audio extraction, automatically handled by yt-dlp)

## Notes

- The application respects YouTube's terms of service
- Download speeds depend on your internet connection and YouTube's servers
- Some videos may not be available for download due to regional restrictions or other limitations
- Always ensure you have the right to download content before doing so

## Error Handling

The application includes comprehensive error handling for common issues:

- Invalid URLs
- Network connectivity problems
- Video availability issues
- Download failures

## Examples

### Download a specific video:

```python
downloader = YouTubeDownloader()
downloader.download_video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
```

### Download playlist (single video only):

The downloader is configured to download single videos only, not entire playlists.

### Custom output directory:

```python
downloader = YouTubeDownloader(output_dir="my_custom_folder")
```
