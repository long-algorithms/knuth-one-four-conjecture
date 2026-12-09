"""Certified binary-window collision counts for a Knuth-conjecture path family.

Usage:
    python knuth_collision_probe.py 30 100 1000 10000 100000 1000000

Requires Python 3 and the MPFR shared library (tested on 64-bit Linux). No Python
packages are required. Output consists of one JSON object per seed. Large seeds
require substantial precision and memory; the million-seed calculation uses about
18.5 million bits of MPFR precision. It does not construct the enormous (n!)!.

Definitions (ordinary iterated factorials, not the double-factorial operation):
    Q = (n!)!, B = log2(Q), A = floor(B), L = floor(log2(B))
    q = floor(log2(L)), H = 2**q, d = ceil(log2(128*L))
    2*q+3 <= j <= L-d
    b_j = (A >> (j-q)) & (H-1)
    M = number of indices j, N_b = multiplicity of word b
    E = sum_b N_b**2, D = number of distinct words

The paths are R**k(F(R**j(Q))), F(x)=x!, R(x)=floor(sqrt(x)). The phases
fractional_part(log2(log2(F(R**j(Q))))) differ from fractional_part(A/2**j)
by one common rotation and an error at most 3/(16*H). Thus their H-bin collision
energy differs from E by a factor of at most three.

Conditional theorem: if E = L**(1+o(1)) along an unbounded sequence of reachable
Q, Knuth's conjecture follows. A missing target m would force every central
q-bit word to avoid one fixed-length binary pattern and hence force
E >= L**(1+epsilon_m)/8 for some epsilon_m>0. The finite computations here
do not establish the required asymptotic bound. An unbounded sequence of arbitrary
seeds n is not enough unless reachability is known or the estimate is uniform.

Certification: MPFR directed rounding encloses log2(Gamma(n!+1)); precision is
increased if the endpoint floors differ. The integer part is accepted only when
the endpoint floors agree. All subsequent bit extraction and counts are exact.
The MPFR binding was checked against direct integer factorials for seeds 3..9.

Random comparison: for M overlapping q-bit windows in a fair random binary word,
the exact expected energy is M+M*(M-1)/H. Overlap does not change this expectation.
"""
import ctypes as C
import ctypes.util
import json
import math
import sys
import time
from array import array


class MPFRStruct(C.Structure):
    _fields_ = [("prec", C.c_long), ("sign", C.c_int),
                ("exp", C.c_long), ("limbs", C.POINTER(C.c_ulong))]


mpfr_path = ctypes.util.find_library("mpfr")
if mpfr_path is None:
    raise RuntimeError("The MPFR shared library is required (e.g. libmpfr.so.6).")
lib = C.CDLL(mpfr_path)
P = C.POINTER(MPFRStruct)
for name, args, res in [
    ("mpfr_init2", [P, C.c_long], None),
    ("mpfr_clear", [P], None),
    ("mpfr_set_str", [P, C.c_char_p, C.c_int, C.c_int], C.c_int),
    ("mpfr_const_log2", [P, C.c_int], C.c_int),
    ("mpfr_lngamma", [P, P, C.c_int], C.c_int),
    ("mpfr_div", [P, P, P, C.c_int], C.c_int),
    ("mpfr_log2", [P, P, C.c_int], C.c_int),
    ("mpfr_get_str", [C.c_void_p, C.POINTER(C.c_long), C.c_int,
                      C.c_size_t, P, C.c_int], C.c_void_p),
    ("mpfr_free_str", [C.c_void_p], None),
]:
    f = getattr(lib, name)
    f.argtypes = args
    f.restype = res

RNDD, RNDU, RNDN = 3, 2, 0


class Num:
    def __init__(self, precision):
        self.v = MPFRStruct()
        lib.mpfr_init2(C.byref(self.v), precision)

    @property
    def p(self):
        return C.byref(self.v)

    def __del__(self):
        lib.mpfr_clear(self.p)

    def exact_binary(self):
        exponent = C.c_long()
        pointer = lib.mpfr_get_str(None, C.byref(exponent), 2, 0, self.p, RNDN)
        try:
            digits = C.string_at(pointer).decode("ascii")
        finally:
            lib.mpfr_free_str(pointer)
        if digits.startswith("-"):
            raise ValueError("Only positive numbers are used")
        return int(digits, 2), exponent.value - len(digits)

    def floor(self):
        mantissa, shift = self.exact_binary()
        return mantissa << shift if shift >= 0 else mantissa >> -shift


def factorial_log_floor(n, guard_bits=128):
    """Return certified floor(log2((n!)!)); lngamma(n!+1) is log((n!)!)."""
    nf = math.factorial(n)
    precision = nf.bit_length() + nf.bit_length().bit_length() + guard_bits
    x, ln2lo, ln2hi, glo, ghi, blo, bhi = [Num(precision) for _ in range(7)]
    assert lib.mpfr_set_str(x.p, format(nf + 1, "x").encode(), 16, RNDN) == 0
    lib.mpfr_const_log2(ln2lo.p, RNDD)
    lib.mpfr_const_log2(ln2hi.p, RNDU)
    lib.mpfr_lngamma(glo.p, x.p, RNDD)
    lib.mpfr_lngamma(ghi.p, x.p, RNDU)
    lib.mpfr_div(blo.p, glo.p, ln2hi.p, RNDD)
    lib.mpfr_div(bhi.p, ghi.p, ln2lo.p, RNDU)
    lower, upper = blo.floor(), bhi.floor()
    if lower != upper:
        return factorial_log_floor(n, guard_bits * 2)
    return lower, precision


def binary_energy(a):
    """Exact q-bit sliding-window counts for the indices used in the proof."""
    L = a.bit_length() - 1
    q = L.bit_length() - 1
    H = 1 << q
    d = (128 * L - 1).bit_length()
    j_min, j_max = 2 * q + 3, L - d
    if j_max < j_min:
        raise ValueError("Seed is too small for the trimmed index range")
    mask = H - 1
    bits = format(a, "b")
    selected = bits[L + 1 - j_max:L + 1 - j_min + q]
    word = int(selected[:q], 2)
    counts = array("I", [0]) * H
    counts[word] = 1
    E, distinct, max_multiplicity = 1, 1, 1
    for digit in selected[q:]:
        word = ((word << 1) & mask) | (digit == "1")
        old = counts[word]
        counts[word] = old + 1
        E += 2 * old + 1
        distinct += (old == 0)
        if old + 1 > max_multiplicity:
            max_multiplicity = old + 1
    J = j_max - j_min + 1
    return {"L": L, "q": q, "H": H, "j_min": j_min, "j_max": j_max,
            "M": J, "distinct_blocks": distinct, "E": E,
            "E_over_M": E/J, "random_word_expected_E_over_M": 1 + (J-1)/H,
            "max_multiplicity": max_multiplicity}


def main():
    for n in map(int, sys.argv[1:] or [30, 100, 300, 1000]):
        if n < 30:
            raise ValueError("Use seeds n >= 30 for this trimmed window family.")
        start = time.monotonic()
        a, precision = factorial_log_floor(n)
        row = {"seed": n, "precision_bits": precision, **binary_energy(a),
               "seconds": round(time.monotonic()-start, 3)}
        print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
