import random
from itertools import combinations

deck = [rank for rank in range(13) for _ in range(4)]
trials = 200000
total = 0
for _ in range(trials):
    hand = random.sample(deck, 5)
    total += sum(1 for a, b in combinations(hand, 2) if a == b)
    print('simulated: ', total/trials)
    print('exact: ', 10*3/51)
