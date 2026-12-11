class SimulatedAnnealing:
    def __init__(self, temp: float = 100.0):
        self.temp = temp
    def schedule(self):
        self.temp *= 0.95
