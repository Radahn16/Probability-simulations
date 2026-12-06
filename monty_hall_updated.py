import numpy as np

rng = np.random.default_rng()
n = 100_000
car = rng.integers(0, 3, n)
pick = rng.integers(0, 3, n)

print('Stay: ', (pick == car).mean())
print('Switch: ', (pick != car).mean())