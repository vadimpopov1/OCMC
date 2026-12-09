import numpy as np

def remove_crc_and_decode(payload_bits, M):
    rx_data_bits = payload_bits[:-M]

    chars = []
    for i in range(0, len(rx_data_bits), 8):
        byte_bits = rx_data_bits[i : i + 8]
        byte_str = ''.join(map(str, byte_bits))
        chars.append(chr(int(byte_str, 2)))

    return ''.join(chars)