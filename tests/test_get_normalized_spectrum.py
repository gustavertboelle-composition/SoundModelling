import soundfile as sf
import numpy as np
from resynthesis.analysis.get_normalized_spectrum import get_normalized_spectrum
import sys

frequency = float(sys.argv[1])
amplitude = float(sys.argv[2])
delta_f = float(sys.argv[3])

duration_sec = 5
sample_rate = 44100

t = np.arange(0, duration_sec*sample_rate) / sample_rate
audio_mono = amplitude * np.sin(2*np.pi*frequency*t)
audio = audio_mono[:, np.newaxis]

frequencies, magnitudes = get_normalized_spectrum(t_0=0, delta_f=delta_f, channel=0, audio=audio, sample_rate=sample_rate)

peak_index = np.argmax(magnitudes)

print(f"Expected frequency: {frequency}")
print(f"Detected frequency: {frequencies[peak_index]}")
print(f"Difference: {frequencies[peak_index] - frequency}")

print(f"Expected magnitude: {amplitude}")
print(f"Detected frequency: {magnitudes[peak_index]}")
print(f"Difference: {magnitudes[peak_index] - amplitude}")

assert frequencies[peak_index] == frequency

assert np.isclose(magnitudes[peak_index], amplitude, atol=1e-6)