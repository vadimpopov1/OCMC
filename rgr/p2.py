import matplotlib.pyplot as plt
import numpy as np

def ascii_encode(text):
    bits = []
    for ch in text:
        bin_str = format(ord(ch), '08b')
        for b in bin_str:
            bits.append(int(b))
    return np.array(bits, dtype=int)

def plot_bits(bits):
    plt.step(np.arange(len(bits)), bits, where='post')
    plt.xlabel('Bit index')
    plt.ylabel('Amplitude')
    plt.yticks([0, 1])
    plt.grid()
    plt.show()