import matplotlib.pyplot as plt
import numpy as np

def bits_to_samples(tx_frame, N):
    return np.repeat(tx_frame, N).astype(float)

def plot_samples(samples):
    plt.plot(samples)
    plt.xlabel('Sample index')
    plt.ylabel('Amplitude')
    plt.grid()
    plt.show()