import matplotlib.pyplot as plt
import numpy as np

def correlator_sync(rx_signal, gold_bits, N):
    gold_samples = np.repeat(gold_bits, N)
    ref_len = len(gold_samples)
    num_shifts = len(rx_signal) - ref_len + 1

    corr = np.zeros(num_shifts)
    for i in range(num_shifts):
        window = rx_signal[i : i + ref_len]
        if np.std(window) > 0:
            corr[i] = np.corrcoef(window, gold_samples)[0, 1]

    sync_start = int(np.argmax(corr))
    synced_signal = rx_signal[sync_start:]

    return sync_start, corr, synced_signal

def plot_correlation(corr: np.ndarray):
    plt.plot(corr)
    plt.xlabel('Sample shift')
    plt.ylabel('Correlation')
    plt.grid()
    plt.show()