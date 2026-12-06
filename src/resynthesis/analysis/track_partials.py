import numpy as np
from resynthesis.data.dataclasses import Peak, Partial

def track_partials(frames: list[list[Peak]], tolerance, frame_rate, time_out, threshold):

    # Script starts from frames: Each frame is a list of Peaks
    # Script converts frames into Partials: Output is a list of Partials, each containing a list of Peaks corresponding to each frame
    partials = [Partial(peaks=[peak]) for peak in frames[0]]

    for i, frame in enumerate(frames[1:], 1):

        unassigned_peaks = frame.copy()

        for partial in partials:

            if not partial.active:
                partial.peaks.append(None)
                continue

            if not unassigned_peaks:
                partial.peaks.append(None)
                continue

            current_frequencies = np.array([peak.frequency for peak in unassigned_peaks])

            last_peak = next(
                (peak for peak in reversed(partial.peaks) if peak is not None),
                None
            )

            differences = np.abs(current_frequencies - last_peak.frequency)
            closest_index = np.argmin(differences)

            if differences[closest_index] <= tolerance * last_peak.frequency:

                current_peak = unassigned_peaks[closest_index]
                partial.peaks.append(current_peak)
                unassigned_peaks.remove(current_peak)

            else:

                partial.peaks.append(None)

            time_out_frames = round(time_out*frame_rate)

            if len(partial.peaks) >= time_out_frames and all(
                peak is None for peak in partial.peaks[-time_out_frames:]
            ):
                partial.active = False

        if unassigned_peaks != []:

            for peak in unassigned_peaks:

                peaks = [None for n in range(i)]
                peaks.append(peak)

                partials.append(Partial(peaks=peaks))

    global_max = max(partial.max_magnitude for partial in partials)

    partials = [partial for partial in partials if partial.max_magnitude > global_max*threshold]

    return partials

            

