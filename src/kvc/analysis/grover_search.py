class GroverSearch:
    def __init__(self, n_items: int):
        self.n = n_items
    def iterations(self) -> int:
        import math
        return int(math.pi / 4 * math.sqrt(self.n))
