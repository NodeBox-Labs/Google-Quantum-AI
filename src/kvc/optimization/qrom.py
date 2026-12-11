import kickmix as km

class QROMUnaryIterator:
    """Unary iteration QROM for FeMoCo data loading."""
    def __init__(self, builder: km.CircuitBuilder, data: list):
        self.builder = builder
        self.data = data

    def build(self):
        # Build unary iteration tree
        return self.builder
