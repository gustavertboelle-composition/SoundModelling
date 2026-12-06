import numpy as np

def get_normalized_spectrum(t_0, delta_f, channel, audio, sample_rate):

    start_index = int(sample_rate * t_0)
    N = int(round(sample_rate / delta_f))

    if audio.shape[1] == 1:
        audio_mono = audio[:, 0]
    else:
        audio_mono = audio[:, channel]
    
    window = audio_mono[start_index:start_index+N]
    window_function = np.hamming(len(window))

    windowed_segment = window_function * window

    spectrum = np.fft.rfft(windowed_segment) * 2 / np.sum(window_function)

    magnitudes = np.abs(spectrum)

    frequencies = np.fft.rfftfreq(N, 1 / sample_rate)

    return frequencies, magnitudes