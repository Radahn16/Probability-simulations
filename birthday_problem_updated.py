import numpy as np 

rng = np.random.default_rng()
b = rng.integers(0, 365, size=(100_000, 23))
b.sort(axis=1)
shared = (np.diff(b, axis=1) == 0).any(axis=1)
print(shared.mean())
