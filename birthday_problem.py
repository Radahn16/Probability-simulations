import random

trials = 100_000
hits = 0

for _ in range (trials):
    birthdays = [random.randint(1, 356) for _ in range(23)]
    if len(set(birthdays)) < 23:
        hits += 1

print(hits/trials)