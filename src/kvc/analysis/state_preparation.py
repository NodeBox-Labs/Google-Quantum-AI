import numpy as np
class StatePreparation:
    def __init__(self, target_state: np.ndarray):
        self.target = target_state
    def prepare(self):
        return self.target
