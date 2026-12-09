import matplotlib.pyplot as plt
import numpy as np

from p2 import ascii_encode, plot_bits
from p3 import POLY, calc_crc
from p4 import generate_gold, plot_frame
from p5 import bits_to_samples, plot_samples
from p6 import insert_with_delay
from p7 import add_noise
from p8 import correlator_sync, plot_correlation
from p9 import samples_to_bits
from p10 import remove_sync
from p11 import check_crc
from p12 import remove_crc_and_decode
from p13 import plot_different_n_spectra, plot_tx_rx_spectra

# 1 Ввод с клавиатуры
name_input = input('Enter "Name Surname": ')

#2 Визуализация + вывод массива ASCII
data_bits = ascii_encode(name_input)
L = len(data_bits)

print(f'Encoded bits (L = {L}):')
print(''.join(map(str, data_bits)))

plot_bits(data_bits)

#3 Вычисление CRC и добавление к данным
crc_bits = calc_crc(data_bits, POLY)
M = len(crc_bits)
data_with_crc = np.concatenate([data_bits, crc_bits])

print(f'CRC bits (M = {M}):')
print(''.join(map(str, crc_bits)))

#4 Генерация последовательности Голда и сборка кадра
gold_bits = generate_gold()
G = len(gold_bits)
tx_frame = np.concatenate([gold_bits, data_bits, crc_bits])

print(f'Gold bits (G = {G}):')
print(''.join(map(str, gold_bits)))
print(f'Frame length (G + L + M = {len(tx_frame)}):')
print(''.join(map(str, tx_frame)))

plot_frame(tx_frame)

#5 Перевод битов во временные отсчёты
N = 10
tx_samples = bits_to_samples(tx_frame, N)
print(f'TX samples: {len(tx_samples)}')
plot_samples(tx_samples)

#6 Вставка сигнала со сдвигом в массив
max_delay = len(tx_samples)
delay = int(input(f'Enter delay (0 to {max_delay}): '))
delayed_signal = insert_with_delay(tx_samples, delay)
print(f'Buffer length: {len(delayed_signal)}, delay: {delay}')
plot_samples(delayed_signal)

#7 Наложение шума
sigma = float(input('Enter sigma: '))
rx_signal = add_noise(delayed_signal, sigma)
plot_samples(rx_signal)

#8 Корреляционный приём и синхронизация
sync_start, corr, synced_signal = correlator_sync(rx_signal, gold_bits, N)
print(f'Detected sync start: {sync_start}')
plot_correlation(corr)

#9 Разбор отсчётов на биты по порогу = 0.5
total_bits = G + L + M
rx_bits = samples_to_bits(synced_signal, N, total_bits, 0.5)
print(f'Demodulated bits (G + L + M = {len(rx_bits)}):')
print(''.join(map(str, rx_bits)))

#10 Удаление синхросигнала
payload_bits = remove_sync(rx_bits, G)
print(f'Payload bits without sync (L + M = {len(payload_bits)}):')
print(''.join(map(str, payload_bits)))

#11 Проверка целостности пакета (CRC)
is_valid, remainder = check_crc(payload_bits, POLY)
print(f'CRC remainder: {"".join(map(str, remainder))}')
if is_valid:
    print('CRC check: OK (no errors detected)')

    #12 Декодирование текста при отсутствии ошибок
    decoded_text = remove_crc_and_decode(payload_bits, M)
    print(f'Decoded text: {decoded_text}')
else:
    print('CRC check: ERROR')

#13 Анализ спектров TX & RX
plot_tx_rx_spectra(tx_samples, rx_signal, N)
plot_different_n_spectra(tx_frame, N)