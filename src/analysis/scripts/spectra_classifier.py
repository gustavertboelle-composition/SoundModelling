from pathlib import Path
import soundfile as sf
import json
import numpy as np
from scipy import signal
import math
import matplotlib.pyplot as plt
import argparse

def classify_spectrum(experiment_filepath, tolerance):

    with open(experiment_filepath, "r", encoding="utf-8") as f:
        exp_metadata = json.load(f)

    chords_path = Path(__file__).resolve().parents[1] / "input" / "pitch_material.json"

    with open(chords_path, "r", encoding="utf-8") as f:
        pitch_material = json.load(f)

    chords = pitch_material["chords"]
    intervals = pitch_material["intervals"]

    peak_frequencies = np.array(exp_metadata["peak_frequencies"])

    peak_cents = ( 1200 * np.log2(peak_frequencies / peak_frequencies[0]) ) % 1200

    detected_pitch_material = {
        "intervals": [],
        "chords": []
    }

    for i, peak_cent in enumerate(peak_cents):

        peak_cents_w_baseline = (peak_cents - peak_cent) % 1200

        for chord, definition in chords.items():

            definition = np.array(definition)

            matches = [
                np.any(np.isclose(peak_cents_w_baseline, pitch, atol=tolerance))
                for pitch in definition
            ]

            is_chord = all(matches)

            if is_chord:
                detected_pitch_material["chords"].append((chord, peak_frequencies[i]))

        for interval, definition in intervals.items():
        
            definition = np.array(definition)

            matches = [
                np.any(np.isclose(peak_cents_w_baseline, pitch, atol=tolerance))
                for pitch in definition
            ]

            is_chord = all(matches)

            if is_chord:
                detected_pitch_material["intervals"].append((interval, peak_frequencies[i]))

    classification_json = {
        "experiment_name": experiment_filepath.stem,
        "pitch_material": detected_pitch_material,
        "tolerance": tolerance
    }

    output_folder = experiment_filepath.parents[0] /  f"chord_labels_t={tolerance}"
    output_folder.mkdir(exist_ok=True)
    output_filepath = output_folder /  str(experiment_filepath.stem + "_chords.json")

    with open(output_filepath, "w", encoding="utf-8") as f:
        json.dump(classification_json, f, indent=4)

if __name__ == '__main__':

    parser = argparse.ArgumentParser()

    parser.add_argument('folder_name')
    parser.add_argument('--tolerance', type=float, default=10.)

    args = parser.parse_args()

    experiment_name = args.folder_name
    tolerance = args.tolerance

    path = Path(__file__).resolve()
    experiment_path = Path(path.parents[1] / "spectra" / experiment_name)

    experiments = [p for p in experiment_path.iterdir() if p.suffix == '.json']

    for experiment in experiments:

        classify_spectrum(experiment, tolerance)



