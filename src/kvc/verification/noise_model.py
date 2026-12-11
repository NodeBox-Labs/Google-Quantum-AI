class NoiseModel:
    def __init__(self, error_rate: float):
        self.p = error_rate
    def depolarize(self):
        return 1.0 - self.p
