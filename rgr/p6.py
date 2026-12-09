import numpy as np

def insert_with_delay(tx_samples, delay):
    total_len = len(tx_samples)
    buffer = np.zeros(2 * total_len, dtype=float)
    buffer[delay : delay + total_len] = tx_samples
    return buffer