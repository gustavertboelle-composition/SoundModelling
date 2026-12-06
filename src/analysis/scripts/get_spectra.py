from pathlib import Path
import soundfile as sf
import json
import numpy as np
from scipy import signal
import math
import matplotlib.pyplot as plt
import argparse

def get_experiments(dir_name):

    root_dir = Path(__file__).resolve().parents[3]

    experiments_dir = Path(root_dir, "src/instruments/modalys/execution/outputs")

    input_dir = experiments_dir / Path(dir_name)

    if not input_dir.exists():
        raise NameError("No such experiment")

    wav_files = [p for p in input_dir.iterdir() if p.suffix == '.wav']
    metadata = [p for p in input_dir.iterdir() if p.suffix == '.json']

    if len(metadata) == 0:
        print("Note: No metadata in experiment")

    # Returns lists of path objects
    return wav_files, metadata

def get_target_frequencies(target_file):

    path = Path(__file__)
    input = path.resolve().parents[0] / "input" / target_file

    with open(input, "r", encoding="utf-8") as f:
        target_json = json.load(f)

    return target_json["target_frequencies"]

def read_wav(file_path):
    audio, samplerate = sf.read(file_path, always_2d=True)
    
    # Determine samples, samplerate and duration
    print("Shape: ", np.shape(audio))
    print("Samplerate: ", samplerate)

    audio_mono = audio[:, 0]
    duration = len(audio_mono) / samplerate
    print("Duration: ", duration)

    # Calculate RMS amplitude

    rms_amplitude = math.sqrt( sum(audio_mono**2) / len(audio_mono) )

    print("RMS amplitude: ", rms_amplitude)

    return audio_mono, samplerate, duration, rms_amplitude

def perform_fft(audio_mono, samplerate, window_duration):
    
    # Perform FFT analysis

    N = int(round(window_duration * samplerate))

    segment = audio_mono[0:N]
    N = len(segment)

    window_function = np.hanning(len(segment))
    windowed_segment = window_function * segment

    result = np.fft.rfft(windowed_segment)
    frequency_bins = np.fft.rfftfreq(N, d=1/samplerate)

    magnitudes = np.abs(result) * 2 / np.sum(window_function)
    phases = np.angle(result)

    return magnitudes, phases, frequency_bins

def extract_prominent_freq(magnitudes, frequency_bins):

    peaks, properties = signal.find_peaks(magnitudes, height=0.0001, prominence=0.0001)

    peak_heights = properties["peak_heights"]
    ordered_indices = np.argsort(peak_heights)[::-1]

    top_ten_indices = ordered_indices[0:10]
    top_ten_peaks = peaks[top_ten_indices]
    top_ten_frequencies = frequency_bins[top_ten_peaks]

    return top_ten_peaks, top_ten_frequencies

def compare_frequencies(target_frequencies, frequencies):

    measurements = []

    for target in target_frequencies:

        deviations = 1200 * np.log2(target / frequencies)
        closest_frequency = frequencies[np.argmin(abs(deviations))]
        smallest_deviation = min(abs(deviations))

        measurements.append([target, closest_frequency, smallest_deviation])

    return measurements

def get_spectra(filename):

    # Load target frequencies
    
    # target_frequencies = get_target_frequencies("targets.json")
    # print("Target: ", target_frequencies, "\n")

    # Load json metadata example

    wav_files, metadata = get_experiments(experiment_name)
    with open(metadata[0], "r", encoding="utf-8") as f:
        json_file = json.load(f)
    # print(json_file["function_name"], "\n")

    # Read audio from experiment folder

    for wav_file in wav_files:

        audio_mono, samplerate, duration, rms_amplitude = read_wav(wav_file)

        magnitudes, phases, frequency_bins = perform_fft(audio_mono, samplerate, 8.0)
        print("FFT stats: ", magnitudes[3], phases[3], frequency_bins[3], "\n")
        max_amplitude = max(magnitudes)
        print("Max magnitude: ", max_amplitude)

        top_ten_peaks, top_ten_frequencies = extract_prominent_freq(magnitudes, frequency_bins)
        print("Top 10 frequencies: ", top_ten_frequencies)

        # measurements = compare_frequencies(target_frequencies, top_ten_frequencies)

        fig, ax = plt.subplots()

        ax.plot(frequency_bins, magnitudes)
        ax.plot(frequency_bins[top_ten_peaks], magnitudes[top_ten_peaks], "x")

        ax.set_xscale("log", base=2)
        ax.set_xlim(left=20, right=20000)

        path = Path(__file__)
        output_path = path.resolve().parents[1] / "spectra" / experiment_name
        output_path.mkdir(parents=True, exist_ok=True)
        output_png_name = output_path / wav_file.stem

        analysis_metadata = {
            "experiment_name": str(wav_file.stem) + "_metadata",
            "audio_filename": str(wav_file),
            "sample_rate": samplerate,
            "duration": duration,
            "rms_amplitude": rms_amplitude,
            "max_amplitude": max_amplitude,
            "peak_frequencies": list(frequency_bins[top_ten_peaks]),
            "peak_magnitudes": list(magnitudes[top_ten_peaks]),
            # "target_frequencies": target_frequencies,
            # "deviations": measurements
        }

        output_metadata_name = output_path / ( str(wav_file.stem) + "_metadata.json" )

        with open(output_metadata_name, "w", encoding="utf-8") as f:
            json.dump(analysis_metadata, f, indent=4)

        plt.savefig(output_png_name)
        plt.close(fig)

if __name__ == '__main__':

    parser = argparse.ArgumentParser()

    parser.add_argument('filename')

    args = parser.parse_args()

    experiment_name = args.filename

    get_spectra(experiment_name)

    