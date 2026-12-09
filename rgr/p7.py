import numpy as np

def add_noise(signal, sigma):
    noise = np.random.normal(0.0, sigma, len(signal))
    return signal + noise