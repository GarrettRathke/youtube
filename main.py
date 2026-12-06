import yt_dlp
from typing import Optional, Union
from pathlib import Path


class YouTubeDownloader:
    """A class to download YouTube videos using yt-dlp."""

    def __init__(self, output_dir="downloads"):
        """Initialize the downloader with an output directory."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        # Configure yt-dlp options
        self.ydl_opts = {
            # Best video up to 720p + best audio, merged by ffmpeg (YouTube rarely serves
            # combined streams anymore); fall back to a single combined file.
            # Prefer H.264 video + AAC audio: YouTube often ranks AV1/VP9 highest, and many
            # players (e.g. stock Linux players) play only the audio of an AV1/VP9 mp4.
            'format': ('bestvideo[height<=720][vcodec^=avc1]+bestaudio[ext=m4a]/'
                       'bestvideo[height<=720][vcodec^=avc1]+bestaudio/'
                       'bestvideo[height<=720]+bestaudio/best[height<=720]/best'),
            'merge_output_format': 'mp4',
            # YouTube requires a JS runtime to solve signature challenges; use Node.
            'js_runtimes': {'node': {}},
            'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),  # Output filename template
            'noplaylist': True,  # Download single video only, not playlist
            'extractaudio': False,  # Keep video format
            'writeinfojson': True,  # Write video metadata to .info.json file
            'writethumbnail': True,  # Download thumbnail
        }

    def download_video(self, url):
        """
        Download a YouTube video from the given URL.
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            bool: True if download successful, False otherwise
        """
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                # Extract video info first
                print(f"Extracting video information from: {url}")
                info = ydl.extract_info(url, download=False)

                title = info.get('title', 'Unknown')
                duration = info.get('duration_string', 'Unknown')
                uploader = info.get('uploader', 'Unknown')

                print(f"Title: {title}")
                print(f"Duration: {duration}")
                print(f"Uploader: {uploader}")
                print(f"Downloading to: {self.output_dir}")

                # Download the video
                ydl.download([url])
                print("✅ Download completed successfully!")
                return True

        except yt_dlp.utils.DownloadError as e:
            print(f"❌ Download error: {e}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return False

    def download_audio_only(self, url):
        """
        Download only the audio from a YouTube video.
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            bool: True if download successful, False otherwise
        """
        audio_opts = self.ydl_opts.copy()
        audio_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
        })

        try:
            with yt_dlp.YoutubeDL(audio_opts) as ydl:
                print(f"Extracting audio from: {url}")
                ydl.download([url])
                print("✅ Audio extraction completed successfully!")
                return True

        except Exception as e:
            print(f"❌ Audio extraction error: {e}")
            return False


def download_facebook_reel(url: str,
                           output_dir: Union[str, Path] = "downloads",
                           cookiefile: Optional[Union[str, Path]] = None) -> Optional[Path]:
    """
    Download a Facebook Reel given `url`.
    Args:
        url: Facebook Reel URL.
        output_dir: Directory to save the downloaded file (default: `downloads`).
        cookiefile: Optional path to a cookies file (Netscape format) for access-restricted reels.

    Returns:
        Path to the downloaded file on success, or None on failure.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        # Prefer H.264 + AAC so the merged mp4 plays everywhere (see YouTubeDownloader).
        'format': ('bestvideo[vcodec^=avc1]+bestaudio[ext=m4a]/'
                   'bestvideo[vcodec^=avc1]+bestaudio/'
                   'bestvideo+bestaudio/best'),
        'merge_output_format': 'mp4',
        'outtmpl': str(output_dir / '%(title)s.%(ext)s'),
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
        # preserve fragments if interrupted
        'continuedl': True,
    }
    if cookiefile:
        ydl_opts['cookiefile'] = str(cookiefile)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Probe info first
            info = ydl.extract_info(url, download=False)
            # Prepare expected filename (may not reflect postprocessor changes)
            filename = Path(ydl.prepare_filename(info))
            # Perform download
            ydl.download([url])
            # If postprocessors changed extension, try to find the actual file
            if not filename.exists():
                # look for files with same stem in output_dir
                stem = filename.stem
                candidates = list(output_dir.glob(f"{stem}.*"))
                if candidates:
                    # pick the most recently modified candidate
                    file_path = max(candidates, key=lambda p: p.stat().st_mtime)
                    return file_path
            return filename if filename.exists() else None

    except yt_dlp.utils.DownloadError as e:
        print(f"Download error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None


def main():
    """
    This function provides a configurable menu to download either a YouTube video/audio
    or a Facebook Reel. It reuses YouTubeDownloader for YouTube downloads and
    download_facebook_reel for Facebook Reels.
    """
    print("🎥 Video Downloader using yt-dlp")
    print("=" * 50)

    downloader = YouTubeDownloader()

    while True:
        print("\nSelect platform:")
        print("1. YouTube")
        print("2. Facebook Reel")
        print("3. Exit")

        platform_choice = input("\nEnter your choice (1-3): ").strip()

        if platform_choice == '3':
            print("Goodbye! 👋")
            break

        if platform_choice == '1':
            # YouTube menu
            while True:
                print("\nYouTube Options:")
                print("1. Download video")
                print("2. Download audio only")
                print("3. Back to platform selection")

                choice = input("\nEnter your choice (1-3): ").strip()

                if choice == '3':
                    break
                if choice not in ['1', '2']:
                    print("❌ Invalid choice. Please enter 1, 2, or 3.")
                    continue

                url = input("Enter YouTube video URL: ").strip()
                if not url:
                    print("❌ Please enter a valid URL")
                    continue

                if choice == '1':
                    success = downloader.download_video(url)
                else:
                    success = downloader.download_audio_only(url)

                if success:
                    print(f"📁 Files saved to: {downloader.output_dir.absolute()}")
                else:
                    print("❌ Download failed. Please try again.")

        elif platform_choice == '2':
            # Facebook Reel flow
            url = input("Enter Facebook Reel URL: ").strip()
            if not url:
                print("❌ Please enter a valid URL")
                continue

            cookie = input("Optional: path to cookies file (press Enter to skip): ").strip()
            cookiefile = cookie if cookie else None

            print(f"Downloading Facebook Reel: {url}")
            file_path = download_facebook_reel(url, output_dir=downloader.output_dir, cookiefile=cookiefile)

            if file_path:
                print(f"✅ Download completed successfully!")
                print(f"📁 Saved to: {file_path.absolute()}")
            else:
                print("❌ Download failed. Please try again.")

        else:
            print("❌ Invalid platform. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
