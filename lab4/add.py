import math
import matplotlib.pyplot as plt
import numpy as np


strem = np.array([int(i) for i in "1101010011011111100000010110101"])

ne_strem = np.array([int(i) for i in "1001000010101110110001111100110"])

# sigma = 0.8

noise = 0.8 * np.random.default_rng().random(31)
strem_noise = strem + noise
ne_strem_noise = ne_strem + noise

print(np.corrcoef(strem, strem_noise)[0, 1])
print(np.corrcoef(ne_strem, ne_strem_noise)[0, 1])

print("-" * 20)

# sigma = 1.5

noise = 1.5 * np.random.default_rng().random(31)
strem_noise = strem + noise
ne_strem_noise = ne_strem + noise

print(np.corrcoef(strem, strem_noise)[0, 1])
print(np.corrcoef(ne_strem, ne_strem_noise)[0, 1])