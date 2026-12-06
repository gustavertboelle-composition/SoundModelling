
import numpy as np
from pathlib import Path
import soundfile as sf
import json
import argparse
from scipy.ndimage import gaussian_filter1d


def additive_synthesis(input_file, amplification=1.0, export_partials: bool=False):

    # Create directories
    script_dir = Path(__file__).resolve().parents[3]

    input_relative_path = Path(input_file)
    input_path = script_dir / input_relative_path
    output_path = input_path.parents[1] / "output"

    output_path.mkdir(parents=True, exist_ok=True)
    output_index = len([x for x in list(output_path.iterdir()) if f"{input_relative_path.stem}.wav" in str(x)]) + 1
    output_filename = output_path / f"{output_index:03d}_{input_relative_path.stem}.wav"

    if export_partials == True:
        partial_output_path = output_path / f"{output_index:03d}_{input_relative_path.stem}_individual"
        partial_output_path.mkdir()

    # Load JSON
    with open(input_path, "r") as f:
        data = json.load(f)

    partials = data["partials"]

    duration_sec = data["metadata"]["parameters"]["duration_sec"]
    sample_rate = data["metadata"]["parameters"]["sample_rate"]
    frame_rate = data["metadata"]["parameters"]["frame_rate"]

    # Plan:
    #
    # Generate list of time-indices t
    # signal = np.zeros_like(t)
    # For partial in partials:
    #   Use frame_rate to map consecutive peaks in partial envelopes to t
    #   Generate t, f(t) and a(t) points at consecutive frames
    #   Then generate the frequency and amplitude envelopes over t, f(t) and a(t) using interp and add to signal
    #       (including accounting for phase accumulation)
    # Write signal to wav and save in output

    # Generate t

    t = np.arange(0, sample_rate * duration_sec) / sample_rate

    signal = np.zeros_like(t)

    frame_time = np.arange(0, duration_sec, 1 / frame_rate)

    # Generate t, f(t) and a(t) points at consecutive frames

    for index, partial in enumerate(partials):

        frequencies = [
            peak["frequency"] if peak is not None else None
            for peak in partial["peaks"]
        ]

        magnitudes = [
            peak["magnitude"] if peak is not None else None
            for peak in partial["peaks"]
        ]

        print("Max frequency: " + str(max(x for x in frequencies if x is not None)))
        print("Max magnitude: " + str(max(x for x in magnitudes if x is not None)))

        if len(frame_time) != len(frequencies) != len(magnitudes):
            raise ValueError(
                f"Frame count mismatch: {len(frame_time)} timestamps "
                f"but {len(frequencies)} frequency and {len(magnitudes)} magnitude values."
            )

        first_frequency = next(x for x in frequencies if x is not None)
        last_frequency = next(x for x in reversed(frequencies) if x is not None)

        first_index = frequencies.index(first_frequency)
        last_index = len(frequencies) - 1 - frequencies[::-1].index(last_frequency)

        for i, frequency in enumerate(frequencies):

            if frequency is not None:
                latest_frequency = frequency
                continue

            if i < first_index:
                frequencies[i] = first_frequency

            if i >= first_index and i <= last_index:
                frequencies[i] = latest_frequency

            if i > last_index:
                frequencies[i] = last_frequency            

        for i, magnitude in enumerate(magnitudes):

            if magnitude is None:
                magnitudes[i] = 0

        smoothed_magnitudes = gaussian_filter1d(magnitudes, sigma=2.0)

        # Generate the frequency and amplitude envelopes over t, f(t) and a(t) using interp and add to signal

        frequency_envelope = np.interp(t, frame_time, frequencies)
        magnitude_envelope = np.interp(t, frame_time, smoothed_magnitudes)

        phase_increments = 2 * np.pi * frequency_envelope / sample_rate

        phase = np.cumsum(phase_increments) - phase_increments[0]

        partial_signal = magnitude_envelope * np.sin(phase)

        signal += partial_signal

        if export_partials == True:
            partial_export_file = partial_output_path / f"Partial_{index:03d}.wav"
            sf.write(partial_export_file, partial_signal*amplification, samplerate=sample_rate)

    sf.write(output_filename, signal*amplification, samplerate=sample_rate)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")
    parser.add_argument("--amplification", type=float, default=1.0)
    parser.add_argument("--partials", action="store_true")

    args = parser.parse_args()

    additive_synthesis(args.input_file, args.amplification, args.partials)