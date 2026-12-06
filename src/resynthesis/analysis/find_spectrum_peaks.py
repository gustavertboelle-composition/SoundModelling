import numpy as np
from scipy.signal import find_peaks
from resynthesis.data.dataclasses import Peak

def find_spectrum_peaks(frequencies, magnitudes, prominence):

    peaks, properties = find_peaks(magnitudes, prominence=prominence)

    peak_objects = [
        Peak(frequency=frequencies[peak], magnitude=magnitudes[peak])
        for peak in peaks
    ]

    return peak_objects

