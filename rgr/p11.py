import numpy as np

def check_crc(payload_bits, poly):
    m = len(poly) - 1
    rem = payload_bits.copy()

    for i in range(len(payload_bits) - m):
      if rem[i] == 1:
        rem[i : i + len(poly)] ^= poly

    remainder = rem[-m:]
    is_valid = bool(np.all(remainder == 0))
    return is_valid, remainder