import soundfile as sf
import numpy as np
from resynthesis.analysis.get_normalized_spectrum import get_normalized_spectrum
from resynthesis.analysis.find_spectrum_peaks import find_spectrum_peaks
from resynthesis.analysis.track_partials import track_partials
from resynthesis.data.dataclasses import Peak, Partial
import sys

frequency = float(sys.argv[1])
amplitude = float(sys.argv[2])
delta_f = float(sys.argv[3])
prominence = float(sys.argv[4])
tolerance = float(sys.argv[5])

framerate = 10
overtones = 5
duration_sec = 3
sample_rate = 44100

samples_per_frame = int(44100 / 10)

t = np.arange(0, duration_sec*sample_rate) / sample_rate

signal = np.zeros_like(t)

for overtone in range(overtones):
    signal += amplitude * np.sin(
        2*np.pi*frequency*(overtone+1)*(t - 0.01*t**2)
    )

audio_mono = signal
audio = audio_mono[:, np.newaxis]

frames = []

for frame in t[::samples_per_frame]:

    frequencies, magnitudes = get_normalized_spectrum(t_0=frame, delta_f=delta_f, channel=0, audio=audio, sample_rate=sample_rate)

    peaks = find_spectrum_peaks(frequencies, magnitudes, prominence)

    frames.append(peaks)

partials = track_partials(frames=frames, tolerance=tolerance)

print(len(partials))

for i, partial in enumerate(partials):
    for frame_index, peak in enumerate(partial.peaks):
        if peak is not None:
            frame_time = (frame_index + 0.5) / framerate
            expected_frequency = frequency * (i+1) * (1 - 0.02*frame_time)

            print(f"Expected frequency: {expected_frequency}")
            print(f"Detected frequency: {peak.frequency}")

            assert np.isclose(peak.frequency, expected_frequency, atol=delta_f / 2)
