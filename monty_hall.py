import random

trials = 100_000
stay_wins = 0
switch_wins = 0

for _ in range(trials):
    doors = [0, 1, 2]
    car = random.choice(doors)
    pick = random.choice(doors)

    host = random.choice([d for d in doors if d !=pick and d !=car])
    switch = [d for d in doors if d !=pick and d !=host][0]

    stay_wins += (pick == car)
    switch_wins += (switch == car)

print("Stay: ", stay_wins/trials)
print("Switch: ", switch_wins/trials)