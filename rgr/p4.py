import matplotlib.pyplot as plt
import numpy as np

def generate_gold(x_init=[1, 0, 0, 1, 0], y_init=[1, 1, 0, 0, 1], length=31):
    x = x_init[:]
    y = y_init[:]
    seq = []

    for _ in range(length):
        seq.append(x[4] ^ y[4])
        fb_x = x[0] ^ x[3]
        fb_y = y[0] ^ y[2]
        x = [fb_x] + x[:-1]
        y = [fb_y] + y[:-1]

    return np.array(seq, dtype=int)

def plot_frame(tx_frame):
    plt.step(np.arange(len(tx_frame)), tx_frame, where='post')
    plt.xlabel('Bit index')
    plt.ylabel('Amplitude')
    plt.yticks([0, 1])
    plt.grid()
    plt.show()