from dataclasses import dataclass

@dataclass
class Peak:
    frequency: float
    magnitude: float

@dataclass
class Partial:
    peaks: list[Peak | None]
    active: bool = True

    @property
    def max_magnitude(self):
        return max(
            peak.magnitude
            for peak in self.peaks
            if peak is not None
        )