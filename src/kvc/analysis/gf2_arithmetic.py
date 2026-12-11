class GF2:
    def __init__(self, primitive_poly: int = 0x11B):
        self.prim = primitive_poly
    def mul(self, a: int, b: int) -> int:
        res = 0
        for i in range(8):
            if (b >> i) & 1: res ^= (a << i)
        for i in range(15, 7, -1):
            if (res >> i) & 1: res ^= (self.prim << (i - 8))
        return res
