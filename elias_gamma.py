#!/usr/bin/env python3
"""Elias gamma/delta coding — universal integer codes. Zero dependencies."""
import math

def gamma_encode(n):
    assert n > 0
    bits = bin(n)[2:]
    return '0'*(len(bits)-1) + bits

def gamma_decode(bitstring):
    zeros = 0
    for c in bitstring:
        if c == '0': zeros += 1
        else: break
    val = int(bitstring[zeros:zeros+zeros+1], 2)
    return val, 2*zeros+1

def delta_encode(n):
    assert n > 0
    bits = bin(n)[2:]
    length = len(bits)
    return gamma_encode(length) + bits[1:]

def delta_decode(bitstring):
    length, consumed = gamma_decode(bitstring)
    val = int('1' + bitstring[consumed:consumed+length-1], 2)
    return val, consumed + length - 1

def test():
    for n in [1,2,3,5,10,42,100,1000]:
        g = gamma_encode(n)
        decoded, _ = gamma_decode(g)
        assert decoded == n, f"Gamma: {n} → {g} → {decoded}"
    for n in [1,2,3,5,10,42,100,1000]:
        d = delta_encode(n)
        decoded, _ = delta_decode(d)
        assert decoded == n, f"Delta: {n} → {d} → {decoded}"
    # Gamma is shorter for small numbers
    assert len(gamma_encode(3)) == 5
    assert len(gamma_encode(1)) == 1
    print("Gamma(42):", gamma_encode(42))
    print("Delta(42):", delta_encode(42))
    print("All tests passed!")

if __name__ == "__main__": test()
