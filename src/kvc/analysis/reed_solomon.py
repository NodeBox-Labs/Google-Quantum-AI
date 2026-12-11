from .gf2_arithmetic import GF2

class ReedSolomonDecoder:
    """Extended Euclidean Algorithm for RS decoding."""
    def __init__(self, nsym: int):
        self.nsym = nsym
        self.gf = GF2()

    def calculate_syndromes(self, msg: list) -> list:
        synd = [0] * self.nsym
        for i in range(self.nsym):
            synd[i] = self._eval_poly(msg, self.gf.mul(2, i))
        return synd

    def _eval_poly(self, poly: list, x: int) -> int:
        y = poly[0]
        for coef in poly[1:]:
            y = self.gf.mul(y, x) ^ coef
        return y
