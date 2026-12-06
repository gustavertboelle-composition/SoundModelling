
import numpy as np
from pathlib import Path
import soundfile as sf
import json
import argparse
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import RegularGridInterpolator

def cross_synthesis(input_file1, input_file2, amplification=1.0, export_partials: bool=False):

    # Create directories
    script_dir = Path(__file__).resolve().parents[3]

    input1_relative_path = Path(input_file1)
    input2_relative_path = Path(input_file2)
    input1_path = script_dir / input1_relative_path
    input2_path = script_dir / input2_relative_path
    output_path = input1_path.parents[1] / "output"    

    output_path.mkdir(parents=True, exist_ok=True)
    output_index = len([x for x in list(output_path.iterdir()) if f"{input1_relative_path.stem}_x_{input2_relative_path.stem}.wav" in str(x)]) + 1
    output_filename = output_path / f"{output_index:03d}_{input1_relative_path.stem}_x_{input2_relative_path.stem}.wav"

    if export_partials == True:
        partial_output_path = output_path / f"{output_index:03d}_{input1_relative_path.stem}_x_{input2_relative_path.stem}_partials"
        partial_output_path.mkdir()

    # Load JSON
    with open(input1_path, "r") as f1:
        data_A = json.load(f1)

    with open(input2_path, "r") as f2:
        data_B = json.load(f2)

    partials = data_A["partials"]

    duration_sec_A = data_A["metadata"]["parameters"]["duration_sec"]
    frame_rate_A = data_A["metadata"]["parameters"]["frame_rate"]

    frames_B = data_B["frames"]
    
    duration_sec_B = data_B["metadata"]["parameters"]["duration_sec"]
    frame_rate_B = data_B["metadata"]["parameters"]["frame_rate"]

    sample_rate = data_A["metadata"]["parameters"]["sample_rate"]

    total_duration_sec = max(duration_sec_A, duration_sec_B)

    # Plan:
    #
    # Generate list of time-indices t (using sample_rate from A)
    # signal = np.zeros_like(t)
    #
    # Cross synthesis: Use pitch from A (partial-first) against amplitudes from B (frames-first)
    #
    # Generate 2D magnitude array (frequencies, frames_B)
    # 
    # for partial in partials:
    #   for i, frequency in frequencies:
    #       (t, f_A(t)) = (frame_time_A[i], frequency)
    #       Bilinear interpolation of (t, f_A(t)) over magnitude_envelopes
    # 
    # Export signal

    # Generate t

    t = np.arange(0, sample_rate * duration_sec_A) / sample_rate

    signal = np.zeros_like(t)

    frame_time_A = np.arange(0, duration_sec_A, 1 / frame_rate_A)
    frame_time_B = np.arange(0, duration_sec_B, 1 / frame_rate_B)

    # Prepare frame-by-frame frequency envelope and smooth

    magnitude_envelopes = []

    for frame in frames_B:
        smoothed_magnitudes = gaussian_filter1d(frame["magnitudes"], sigma=2.0)
        magnitude_envelopes.append(smoothed_magnitudes)

    magnitude_envelopes = np.array(magnitude_envelopes)

    if len(frame_time_B) != len(frames_B):
                raise ValueError(
                    f"Frame count mismatch: {len(frame_time_B)} timestamps "
                    f"but {len(frame["frequencies"])} frequency values from B."
                )

    interpolator = RegularGridInterpolator(
        (frame_time_B, frame["frequencies"]),
        magnitude_envelopes,
        bounds_error=False,
        fill_value=0.0
    )

    # Synthesis: frequency_envelopes: (partials, samples), magnitude_envelopes: (magnitudes, frames)

    for partial in partials:
    
        frequencies = [
                peak["frequency"] if peak is not None else None
                for peak in partial["peaks"]
            ]

        if len(frame_time_A) != len(frequencies):
            raise ValueError(
                f"Frame count mismatch: {len(frame_time_A)} timestamps "
                f"but {len(frequencies)} frequency values from A."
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

        frequency_envelope = np.interp(t, frame_time_A, frequencies)

        query_points = np.column_stack((t, frequency_envelope))

        amplitude_envelope = interpolator(query_points)

        phase_increments = 2 * np.pi * frequency_envelope / sample_rate
        
        phase = np.cumsum(phase_increments) - phase_increments[0]

        partial_signal = amplitude_envelope * np.sin(phase)

        signal += partial_signal

    sf.write(output_filename, signal*amplification, samplerate=sample_rate)        

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file1")
    parser.add_argument("input_file2")
    parser.add_argument("--amplification", type=float, default=1.0)
    parser.add_argument("--partials", action="store_true")

    args = parser.parse_args()

    cross_synthesis(args.input_file1, args.input_file2, args.amplification, args.partials)