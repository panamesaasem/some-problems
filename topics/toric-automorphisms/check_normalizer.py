"""Cross-check the arithmetic description against nested Poisson brackets.

Run with Python 3.10+ and assertions enabled. Only finite ranges are checked.
Weights (a,b) encode Hamiltonians x^(a+1) y^(b+1).
"""
from collections import deque
from math import comb, gcd


def bracket_weights(d, e, inverse, cutoff):
    shifts = [(-1, n) for n in range(e, cutoff + 2, d)]
    shifts += [(n, -1) for n in range(inverse, cutoff + 2, d)]
    seen = set(shifts)
    todo = deque(shifts)
    while todo:
        i, j = todo.popleft()
        for u, v in shifts:
            if i + j + u + v > cutoff:
                continue
            if (i + 1) * (v + 1) == (j + 1) * (u + 1):
                continue
            new = i + u, j + v
            if new not in seen:
                seen.add(new)
                todo.append(new)
    return seen


def arithmetic(a, b, d, e, inverse):
    h = (e * inverse - 1) // d
    r, s = (a + inverse * b) // d, (e * a + b) // d
    # The first congruence fixes L modulo h once K is chosen.
    for K in range(h):
        L = (r - inverse * K) % h
        n, m = r - L - inverse * K, s - e * L - K
        assert n % h == m % h == 0
        if n > 0 and m > 0:
            return True
    return False


def main():
    pairs = count = 0
    for d in range(3, 41):
        for e in range(2, d):
            if gcd(d, e) != 1:
                continue
            inverse = pow(e, -1, d)
            pairs += 1
            cutoff = 100
            reached = bracket_weights(d, e, inverse, cutoff)
            missing = set()
            for a in range(cutoff + 1):
                for b in range((-e * a) % d, cutoff - a + 1, d):
                    if a + b == 0:
                        continue
                    count += 1
                    ok = arithmetic(a, b, d, e, inverse)
                    assert ok == ((a, b) in reached), (d, e, a, b)
                    if not ok:
                        missing.add((a, b))
            assert (not missing) == (e * inverse == d + 1)
            if e * inverse > d + 1:
                assert (1, d-e) in missing
            if (d, e) == (4, 3):
                assert missing == {(1, 1), (4, 0), (0, 4), (3, 3)}
            if e == d - 1 and d * ((d-2) + (d-3)*e) <= cutoff:
                assert len(missing) == comb(d+1, 3) - 2*d + 2
    print(f"Matched {pairs} pairs and {count} invariant weights.")


if __name__ == "__main__":
    main()
