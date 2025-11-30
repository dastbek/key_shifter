import soundfile as sf
import pyrubberband as pyrb
from pathlib import Path


class AudioProcessor:
    def __init__(self):
        pass

    def shift(self, audio_path:Path, semitones:int, output_name: str = None) -> Path:
        """Imagine writing function description, ew"""
        data, sr = sf.read(audio_path)
        shifted = pyrb.pitch_shift(data, sr, n_steps=semitones)

        if output_name:
            out_path = audio_path.parent / f"{output_name}.wav"
        else:
            out_path = audio_path.parent / "audio_shifted.wav" #just a default name


        sf.write(out_path, shifted, sr)
        return out_path
