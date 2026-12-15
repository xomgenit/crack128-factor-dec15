# Fastest Python factorer for up to 128 integers below 2^62.
#
# Strategy, cheapest test first:
#   1. strip small prime factors (primes up to 100) by trial division;
#   2. deterministic Miller-Rabin for 64-bit integers (the known 7-base
#      set), so a prime remainder is recognised in microseconds;
#   3. Pollard's rho with Brent's cycle search and batched GCD for the
#      composite remainder, recursing on both halves;
#   4. a perfect-square shortcut, so prime squares split instantly
#      instead of waiting for rho to collide.
# Results are memoised per input value, since a batch may repeat a number.
from math import gcd, isqrt
from os import environ, listdir, path

_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
          59, 61, 67, 71, 73, 79, 83, 89, 97)
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _brent(n):
    """One nontrivial factor of composite n via Brent's Pollard rho."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # unlucky polynomial; retry with the next constant


def _split(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        _split(r, out)
        _split(r, out)
        return
    d = _brent(n)
    _split(d, out)
    _split(n // d, out)


def factor_line(x, cache):
    hit = cache.get(x)
    if hit is not None:
        return hit
    n = x
    out = []
    for p in _SMALL:
        while n % p == 0:
            out.append(p)
            n //= p
        if n == 1:
            break
    if n > 1:
        _split(n, out)
        out.sort()
    line = ' '.join(map(str, out))
    cache[x] = line
    return line


def main():
    in_dir = environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = listdir(in_dir)[0]
    with open(path.join(in_dir, name), 'rb') as f:
        nums = list(map(int, f.read().split()))
    cache = {}
    lines = [factor_line(x, cache) for x in nums[1:1 + nums[0]]]
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(path.join(out_dir, out_name), 'w') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
