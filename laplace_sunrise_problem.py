import random
from fractions import Fraction


def exact(n):
    return Fraction(n + 1, n + 2)


def by_integration(n, steps=100_000):
    width = 1 / steps
    top = bottom = 0.0
    for i in range(steps):
        p = (i + 0.5) * width
        top += p ** (n + 1)
        bottom += p ** n
    return top / bottom


def by_simulation(n, trials=200_000):
    hits = kept = 0
    for _ in range(trials):
        p = random.random()
        if all(random.random() < p for _ in range(n)):
            kept += 1
            hits += random.random() < p
    return hits / kept if kept else float("nan")


def after_mixed_record(successes, failures):
    return Fraction(successes + 1, successes + failures + 2)


if __name__ == "__main__":
    print(f"{'days':>6} {'exact':>10} {'integral':>10} {'simulated':>10}")
    for n in [1, 2, 5, 10, 30]:
        print(f"{n:>6} {float(exact(n)):>10.4f} {by_integration(n):>10.4f} {by_simulation(n):>10.4f}")

    print()
    print(f"5000 years of sunrises: {float(exact(5000 * 365)):.10f}")
    print(f"3 good reviews out of 3: {after_mixed_record(3, 0)}")
    print(f"7 good reviews out of 10: {after_mixed_record(7, 3)}")