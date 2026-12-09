import numpy as np

POLY = np.array([1, 1, 1, 1, 1, 1, 1, 1], dtype=int)

def calc_crc(data_bits, poly=POLY):
    m = len(poly) - 1
    rem = np.concatenate([data_bits, np.zeros(m, dtype=int)])

    for i in range(len(data_bits)):
        if rem[i] == 1:
            rem[i : i + len(poly)] ^= poly

    return rem[-m:]