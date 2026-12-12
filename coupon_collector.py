import random

deck = []
for rank in range(13):
    for suit in range(4):
        deck.append(rank)

trials = 200000
total_pairs = 0

for i in range(trials):
    hand = random.sample(deck, 5)
    for a in range(5):
        for b in range(a + 1, 5):
            if hand[a] == hand[b]:
                total_pairs += 1

print("simulated:", round(total_pairs / trials, 4))
print("exact:", round(10 * 3 / 51, 4))