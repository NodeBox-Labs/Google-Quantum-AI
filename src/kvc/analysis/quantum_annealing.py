class QuantumAnnealing:
    def __init__(self, temp: float):
        self.temp = temp
    def schedule(self, time: float):
        return time / self.temp
