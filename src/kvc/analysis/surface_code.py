import numpy as np

class SurfaceCode:
    """Rotated Surface Code for DQI repetition factor R(eps)."""
    def __init__(self, distance: int = 3, physical_error: float = 0.001):
        self.d = distance
        self.p = physical_error

    def logical_error_rate(self) -> float:
        # Threshold is ~1%, below threshold error drops exponentially
        if self.p > 0.01:
            return 0.5
        return 0.1 * (self.p / 0.01) ** ((self.d + 1) // 2)

    def repetition_factor(self) -> float:
        eps_L = self.logical_error_rate()
        return 1.0 / eps_L if eps_L > 0 else float('inf')
