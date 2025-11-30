import subprocess
from yt_dlp import YoutubeDL
from pathlib import Path



class VideoProcessor:
    def __init__(self, download_dir='downloads'):
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(parents=True, exist_ok=True)
        self.last_title = "video"  # default title

    def download(self, url:str) -> Path:
        output_path = str(self.download_dir / "%(title)s.%(ext)s")
        opts = {
            "format": "bestvideo+bestaudio",
            "outtmpl": output_path
        }
        with YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)

        # Find resulting file
        ext = info.get('ext', 'mp4') #mp4 default as extension
        title = info.get('title', 'video').replace("/", "_") 
        file = self.download_dir / f"{title}.{ext}"

        if file.exists():
            self.last_title = title  # save for audio naming
            return file

        raise FileNotFoundError("Downloaded video file not found.")

    def extract_audio(self, video_path:Path) -> Path:
        audio_path = self.download_dir / "audio.wav"
        cmd = [
            "ffmpeg", "-y",
            "-i", str(video_path),
            "-vn",
            "-acodec", "pcm_s16le",
            str(audio_path)
        ]
        subprocess.run(cmd, check=True) # ffmpeg has to be run as shell command, which is stupid
        return audio_path

    def merge(self, video_path:Path, shifted_audio_path:Path, output_name: str = None) -> Path:
        
        print(video_path)
        output_path = self.download_dir / f"{self.last_title}_shifted.mp4"
        cmd = [
            "ffmpeg", "-y",
            "-i", str(video_path),
            "-i", str(shifted_audio_path),
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:v", "copy",
            "-shortest",
            str(output_path)
        ]
        subprocess.run(cmd, check=True)
        return output_path
    

