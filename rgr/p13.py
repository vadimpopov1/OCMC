import matplotlib.pyplot as plt
import numpy as np

def calc_spectrum(signal):
    n_fft = len(signal)
    spec = np.abs(np.fft.fftshift(np.fft.fft(signal))) / n_fft
    freqs = np.fft.fftshift(np.fft.fftfreq(n_fft, d=1.0))
    return freqs, spec

def plot_tx_rx_spectra(tx_samples, rx_signal, N):
    f_tx, s_tx = calc_spectrum(tx_samples)
    f_rx, s_rx = calc_spectrum(rx_signal)

    plt.figure(figsize=(12, 4))
    plt.plot(f_rx, s_rx, label='RX signal (with noise)', alpha=0.8)
    plt.plot(f_tx, s_tx, label='TX signal (clean)', linewidth=1.5)
    plt.xlabel('Normalized frequency (f / fs)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid()
    plt.show()

def plot_different_n_spectra(tx_frame, N_base):
    n_values = [N_base // 2, N_base, N_base * 2]

    plt.figure(figsize=(12, 4))
    for n_val in n_values:
        sig = np.repeat(tx_frame, n_val).astype(float)
        f, s = calc_spectrum(sig)
        plt.plot(f, s, label=f'N = {n_val}', alpha=0.85)

    plt.xlabel('Normalized frequency (f / fs)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid()
    plt.show()