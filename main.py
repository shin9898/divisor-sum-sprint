"""Divisor Sum Sprint: print sigma(X), the sum of all positive divisors of X.

Input: N, then N lines each holding one X (2 <= X < 2^62).
Output: one line per X with sigma(X) as an exact decimal integer.

The grader hands the case in /input/<id>.in and reads /output/<id>.out.
Without /input the program falls back to stdin -> stdout (local runs).

Factorisation: small primes are stripped with one gcd against their
product, Miller-Rabin with a base set that is deterministic below 2^64
separates primes, and Pollard's rho in Brent's form (batched gcd, fixed
constants so every run writes the same bytes) splits the composites.
Standard library only.
"""

import os
import sys
from math import gcd, isqrt

# Primes below SMALL_LIMIT are found by trial division; everything left
# after that has only prime factors >= SMALL_LIMIT.
SMALL_LIMIT = 1024


def _small_primes(limit):
    sieve = bytearray([1]) * limit
    sieve[0] = sieve[1] = 0
    for i in range(2, isqrt(limit - 1) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytes(len(range(i * i, limit, i)))
    return [i for i in range(limit) if sieve[i]]


SMALL_PRIMES = _small_primes(SMALL_LIMIT)
SMALL_PRODUCT = 1
for _p in SMALL_PRIMES:
    SMALL_PRODUCT *= _p
del _p
# A cofactor below this bound with no factor < SMALL_LIMIT is prime.
SMALL_SQUARE = SMALL_LIMIT * SMALL_LIMIT

# Sinclair's 7 bases: a strong probable prime to all of them below 2^64
# is prime, so the test is exact over the whole input range.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Exact primality for odd n >= SMALL_LIMIT with no factor < SMALL_LIMIT."""
    if n < SMALL_SQUARE:
        return True
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    m = n - 1
    for a in MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == m:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == m:
                break
        else:
            return False
    return True


def rho(n):
    """A nontrivial factor of composite n (odd, no factor < SMALL_LIMIT).

    Brent's cycle search on y -> y^2 + c, with the differences multiplied
    together and checked by one gcd every BATCH steps. When the batch
    overshoots (gcd == n) the steps since its start are replayed one by
    one; when that still gives n, the next c is tried. The starting point
    and the c sequence are fixed, so the result never varies between runs.
    """
    batch = 128
    c = 1
    while True:
        y = 2
        x = 2
        ys = 2
        g = 1
        q = 1
        r = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                for _ in range(batch if batch < r - k else r - k):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g != 1:
                    break
                k += batch
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def add_factors(n, factors):
    """Add the prime factorisation of n (no factor < SMALL_LIMIT) to factors."""
    stack = [n]
    while stack:
        n = stack.pop()
        if is_prime(n):
            factors[n] = factors.get(n, 0) + 1
            continue
        r = isqrt(n)
        if r * r == n:
            stack.append(r)
            stack.append(r)
            continue
        d = rho(n)
        stack.append(d)
        stack.append(n // d)


def sigma(x):
    """Sum of all positive divisors of x >= 1, as an exact integer."""
    # Factor 2: count trailing zero bits.
    tz = (x & -x).bit_length() - 1
    x >>= tz
    total = (2 << tz) - 1
    # Other primes below SMALL_LIMIT: one gcd tells which ones divide x.
    g = gcd(x, SMALL_PRODUCT)
    if g > 1:
        for p in SMALL_PRIMES:
            if g % p == 0:
                x //= p
                pe = p * p
                while x % p == 0:
                    x //= p
                    pe *= p
                total *= (pe - 1) // (p - 1)
                g //= p
                if g == 1:
                    break
    if x > 1:
        factors = {}
        add_factors(x, factors)
        for p, e in factors.items():
            total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def solve(text):
    tokens = text.split()
    count = int(tokens[0])
    cache = {}
    lines = []
    for token in tokens[1:count + 1]:
        x = int(token)
        s = cache.get(x)
        if s is None:
            s = cache[x] = sigma(x)
        lines.append(str(s))
    return "\n".join(lines) + "\n"


def main():
    input_dir = "/input"
    if os.path.isdir(input_dir):
        names = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
        for name in names:
            with open(os.path.join(input_dir, name)) as f:
                answer = solve(f.read())
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
                f.write(answer)
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
