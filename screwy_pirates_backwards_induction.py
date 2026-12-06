import math


def pirates(coins=100, max_n=1000):
    alloc = [coins]
    table = [(1, 0, coins)]
    zero_step = None

    for k in range(2, max_n + 1):
        need = math.ceil(k / 2) - 1
        order = sorted(range(k - 1), key=lambda i: alloc[i])
        bribed = order[:need]
        cost = sum(alloc[i] + 1 for i in bribed)

        if cost > coins:
            return zero_step, k, table

        new = [0] * (k - 1)
        for i in bribed:
            new[i] = alloc[i] + 1
        alloc = new + [coins - cost]
        table.append((k, cost, coins - cost))

        if coins - cost == 0 and zero_step is None:
            zero_step = k

    return zero_step, None, table


if __name__ == "__main__":
    coins = 100
    zero_step, death_step, table = pirates(coins)

    print(f"{'Pirates':>7} | {'Gives away':>10} | {'Keeps':>5}")
    print("-" * 30)
    for n, given, kept in table:
        print(f"{n:>7} | {given:>10} | {kept:>5}")

    print()
    print(f"Senior first keeps 0 coins at:     {zero_step} pirates")
    if death_step:
        print(f"Senior is first thrown overboard at: {death_step} pirates "
              f"(needs {math.ceil(death_step / 2) - 1} bribes, has only {coins} coins)")