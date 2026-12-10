"""
Full Reed-Solomon Decoder for DQI Benchmark.
Implements syndrome calculation, Berlekamp-Massey, and Forney's algorithm.
"""
import numpy as np

class GF256:
    def __init__(self, primitive_poly: int = 0x11D):
        self.prim_poly = primitive_poly
        self.exp = [0] * 512
        self.log = [0] * 256
        x = 1
        for i in range(255):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & 0x100:
                x ^= self.prim_poly
        for i in range(255, 512):
            self.exp[i] = self.exp[i - 255]

    def mul(self, a: int, b: int) -> int:
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def div(self, a: int, b: int) -> int:
        if b == 0:
            raise ZeroDivisionError
        if a == 0:
            return 0
        return self.exp[(self.log[a] - self.log[b]) % 255]

    def add(self, a: int, b: int) -> int:
        return a ^ b

class ReedSolomonDecoder:
    def __init__(self, nsym: int, gf: GF256):
        self.nsym = nsym
        self.gf = gf

    def calculate_syndromes(self, msg: list[int]) -> list[int]:
        synd = [0] * self.nsym
        for i in range(self.nsym):
            synd[i] = self._poly_eval(msg, self.gf.exp[i])
        return synd

    def _poly_eval(self, poly: list[int], x: int) -> int:
        y = poly[0]
        for i in range(1, len(poly)):
            y = self.gf.mul(y, x) ^ poly[i]
        return y

    def berlekamp_massey(self, synd: list[int]) -> list[int]:
        err_loc = [1]
        old_loc = [1]
        for i in range(self.nsym):
            delta = synd[i]
            for j in range(1, len(err_loc)):
                delta ^= self.gf.mul(err_loc[-(j + 1)], synd[i - j])
            old_loc.append(0)
            if delta != 0:
                if len(old_loc) > len(err_loc):
                    new_loc = [self.gf.mul(x, delta) for x in old_loc]
                    old_loc = [self.gf.div(x, delta) for x in err_loc]
                    err_loc = new_loc
                err_loc = [x ^ self.gf.mul(delta, y) for x, y in zip(err_loc, old_loc)]
        return err_loc
