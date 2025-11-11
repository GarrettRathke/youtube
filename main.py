
import yt_dlp
import os
from pathlib import Path


class YouTubeDownloader:
    """A class to download YouTube videos using yt-dlp."""
    
    def __init__(self, output_dir="downloads"):
        """Initialize the downloader with an output directory."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Configure yt-dlp options
        self.ydl_opts = {
            'format': 'best[height<=720]',  # Download best quality up to 720p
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


def main():
    """
    This function downloads a YouTube video given its URL and saves it to the local filesystem.
    """
    print("🎥 YouTube Video Downloader using yt-dlp")
    print("=" * 50)
    
    # Create downloader instance
    downloader = YouTubeDownloader()
    
    while True:
        print("\nOptions:")
        print("1. Download video")
        print("2. Download audio only")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '3':
            print("Goodbye! 👋")
            break
        elif choice in ['1', '2']:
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
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()