"""Check all predicted pairs against direct modular reduction. No dependencies."""
import argparse
from collections import defaultdict
from math import isqrt


def smallest_prime_table(limit):
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for m in range(p * p, limit + 1, p):
                if spf[m] == m:
                    spf[m] = p
    return spf


def divisors(n, spf, power=1):
    """Positive divisors of n**power."""
    ds = [1]
    while n > 1:
        p = spf[n]
        r = 0
        while n % p == 0:
            n //= p
            r += 1
        ds = [d * p**i for i in range(1 + power * r) for d in ds]
    return ds


def predicted_pairs(K, bound, spf):
    pairs = defaultdict(list)
    later = []
    for C in range(1, bound // K + 1):
        H, B = 0, 1
        j = 0
        while True:
            j += 1
            H += K * C * B
            if H > bound:
                break
            previous = B
            B += K * H - (1 if j % 2 else -1)
            assert H**2 == C * B * previous
            if j % 2:
                pairs[H].extend((g * previous, g * B) for g in divisors(C, spf))
                if j > 1:
                    later.append((K * H - 1, C, j, previous, B))
    return pairs, sorted(later)


def check(K, bound, spf):
    predicted, later = predicted_pairs(K, bound, spf)
    tested_pairs = 0
    prime_loss = 0.0
    total_candidates = 0
    for h in range(1, bound + 1):
        q = K * h - 1
        if q == 1:
            continue
        seen, observed = {}, []
        for d in divisors(h, spf, 2):
            r = (-K * d) % q
            if r in seen:
                observed.append(tuple(sorted((d, seen[r]))))
            seen[r] = d
        assert sorted(observed) == sorted(predicted.get(h, [])), (K, h, observed)
        total_candidates += len(seen) + len(observed)
        tested_pairs += len(observed)
        if spf[q] == q:
            prime_loss += len(observed) / q
    print(f"K={K}, h≤{bound}, candidates={total_candidates}, pairs={tested_pairs}, "
          f"prime loss={prime_loss:.8f}")
    for label, entries in (
        ("first later pair", later),
        ("first later pair at prime q", [t for t in later if spf[t[0]] == t[0]]),
    ):
        if entries:
            q, C, j, smaller, larger = entries[0]
            print(f"  {label}: q={q}, C={C}, j={j}, B_prev={smaller}, B={larger}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=150000)
    parser.add_argument("--K", nargs="+", type=int, default=[2, 3, 4, 5, 6, 7, 8])
    args = parser.parse_args()
    if args.bound < 1 or min(args.K) < 2:
        parser.error("positive bound and K ≥ 2 required")
    if not __debug__:
        parser.error("run without -O so that assertions are active")
    table = smallest_prime_table(max(args.K) * args.bound)
    for numerator in args.K:
        check(numerator, args.bound, table)
