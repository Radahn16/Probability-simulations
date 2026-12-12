import random

n = 6
trials = 100000

exact = 0
for k in range(1, n + 1):
    exact += n / k

total_rolls = 0
for i in range(trials):
    seen = set()
    rolls = 0
    while len(seen) < n:
        seen.add(random.randint(1, n))
        rolls += 1
    total_rolls += rolls

print("coupon collector, n =", n)
print("exact:", round(exact, 2))
print("simulated:", round(total_rolls / trials, 2))
print()


def play():
    flips = 1
    while random.random() < 0.5:
        flips += 1
    return 2 ** flips


print("st petersburg")
for games in [100, 10000, 1000000]:
    winnings = 0
    for i in range(games):
        winnings += play()
    print(games, "games, average win:", round(winnings / games, 2))

print("if the casino can only pay 2^20, EV =", 20 + 1)