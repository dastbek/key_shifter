
from audio_processor import AudioProcessor
from video_processor import VideoProcessor
from cli import CLI

def main():
    parser = CLI.build_parser()
    args = parser.parse_args()

    vp = VideoProcessor(download_dir=args.workdir)
    ap = AudioProcessor()

    print("Downloading video...")
    video_path = vp.download(args.url)

    print("Extracting audio...")
    audio_path = vp.extract_audio(video_path)

    print(f"Shifting audio by {args.shift} semitones...")
    shifted_audio_path = ap.shift(audio_path, args.shift, output_name=vp.last_title)

    print("Merging video with shifted audio...")
    output_path = vp.merge(video_path, shifted_audio_path)

    print(f"Done! Output saved to: {output_path}")

if __name__ == "__main__":
    main()