import numpy as np
from resynthesis.analysis.track_partials import track_partials
from resynthesis.analysis.find_spectrum_peaks import find_spectrum_peaks
from resynthesis.analysis.get_normalized_spectrum import get_normalized_spectrum
from resynthesis.data.dataclasses import Peak, Partial
import argparse
from pathlib import Path
import soundfile as sf
import json

def generate_partials_json(input_file, delta_f, duration_sec, prominence, t_0, channel, frame_rate):

    # Create directories
    script_dir = Path(__file__).resolve().parents[3]

    # input_file like projects/first_project/input/Bb0_ff_001.wav
    input_relative_path = Path(input_file)

    input_path = script_dir / input_relative_path
    output_path = input_path.parents[1] / "data"

    output_path.mkdir(parents=True, exist_ok=True)
    output_index = len(list(output_path.iterdir())) + 1
    output_filename = output_path / f"{output_index:03d}_{input_relative_path.stem}_frames.json"

    # Read and manipulate soundfile
    audio, sample_rate = sf.read(input_path, always_2d=True)
    print("Peak amplitude:", np.max(np.abs(audio)))
    print("RMS amplitude:", np.sqrt(np.mean(audio**2)))

    if t_0 + duration_sec > len(audio) / sample_rate:
        raise ValueError("Requested start time and duration exceeds input recording")

    samples_per_frame = int(sample_rate / frame_rate)
    t = np.arange(t_0 * sample_rate, (duration_sec + t_0) * sample_rate) / sample_rate
    frame_times = np.arange(t_0, t_0 + duration_sec, 1 / frame_rate)

    frames = []

    for frame in frame_times:

        frequencies, magnitudes = get_normalized_spectrum(t_0=frame, delta_f=delta_f, channel=channel, audio=audio, sample_rate=sample_rate)

        # print("Maximum magnitude:", np.max(magnitudes))
        # print("Frequency at maximum:", frequencies[np.argmax(magnitudes)])

        frames.append({"frequencies": frequencies.tolist(), "magnitudes": magnitudes.tolist()})

    data = {
            "metadata": {
                "input_file": input_file,
                "parameters": {
                    "t_0": t_0,
                    "delta_f": delta_f,
                    "frame_rate": frame_rate,
                    "duration_sec": duration_sec,
                    "channel": channel,
                    "sample_rate": sample_rate,
                    "prominence": prominence
                }  
            },
            "frames": frames
        }

    with open(output_filename, "w") as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Analyse an audio recording and generate fft frames."
    )

    parser.add_argument("input_file", type=str)
    parser.add_argument("delta_f", type=float)
    parser.add_argument("duration_sec", type=float)
    parser.add_argument("--t_0", type=float, default=0)
    parser.add_argument("--channel", type=int, default=0)
    parser.add_argument("--prominence", type=float, default=0.0001)
    parser.add_argument("--frame_rate", type=float, default=10)

    args = parser.parse_args()

    generate_partials_json(
        input_file=args.input_file,
        t_0=args.t_0,
        delta_f=args.delta_f,
        frame_rate=args.frame_rate,
        duration_sec=args.duration_sec,
        channel=args.channel,
        prominence=args.prominence
    )