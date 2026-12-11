class GradientDescent:
    def __init__(self, lr: float = 0.01):
        self.lr = lr
    def step(self, grad):
        return grad * self.lr
