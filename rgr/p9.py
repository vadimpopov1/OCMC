import numpy as np

def samples_to_bits(synced_signal, N, total_bits, threshold):
    rx_bits = []
    for i in range(total_bits):
        bit_samples = synced_signal[i * N : (i + 1) * N]
        if np.mean(bit_samples) > threshold:
            rx_bits.append(1)
        else:
            rx_bits.append(0)
    return np.array(rx_bits, dtype=int)