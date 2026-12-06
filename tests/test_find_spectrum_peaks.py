import soundfile as sf
import numpy as np
from resynthesis.analysis.get_normalized_spectrum import get_normalized_spectrum
from resynthesis.analysis.find_spectrum_peaks import find_spectrum_peaks
from resynthesis.data.dataclasses import Peak
import sys

frequency = float(sys.argv[1])
amplitude = float(sys.argv[2])
delta_f = float(sys.argv[3])
prominence = float(sys.argv[4])

duration_sec = 5
sample_rate = 44100

t = np.arange(0, duration_sec*sample_rate) / sample_rate
audio_mono = amplitude * np.sin(2*np.pi*frequency*t)
audio = audio_mono[:, np.newaxis]

frequencies, magnitudes = get_normalized_spectrum(t_0=0, delta_f=delta_f, channel=0, audio=audio, sample_rate=sample_rate)

peak_objects = find_spectrum_peaks(frequencies, magnitudes, prominence)

peak_frequencies = np.array([peak.frequency for peak in peak_objects])
peak_magnitudes = np.array([peak.magnitude for peak in peak_objects])

closest_f_index = np.argmin(np.abs(peak_frequencies - frequency))

print(f"Expected frequency: {frequency}")
print(f"Detected frequencies: {peak_frequencies}")
print(f"Distance to closest: {peak_frequencies[closest_f_index] - frequency}")

print(f"Expected magnitude: {amplitude}")
print(f"Detected magnitude: {peak_magnitudes[closest_f_index]}")
print(f"Distance to closest: {amplitude - peak_magnitudes[closest_f_index]}")

assert np.isclose(peak_frequencies[closest_f_index], frequency, atol=delta_f / 2)