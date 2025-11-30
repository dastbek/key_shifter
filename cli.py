import argparse

class CLI:
    @staticmethod
    def build_parser():
        parser = argparse.ArgumentParser(
            description="Download and pitch-shift karaoke videos."
        )

        parser.add_argument(
            "--url", required=True,
            help="YouTube video URL"
        )

        parser.add_argument(
            "--shift", type=int, default=0,
            help="Pitch shift in semitones (e.g., -3 = down 3, +2 = up 2)"
        )

        parser.add_argument(
            "--workdir", default="work",
            help="Working directory for temp and output files"
        )

        return parser