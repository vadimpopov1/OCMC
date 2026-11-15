import math
import matplotlib.pyplot as plt

f_carrier = 1.8
f_mhz = f_carrier * 1000
area_total = 100.0
tx_power_bs = 46.0
ant_gain_bs = 21.0
mimo_gain = 3.0
feeder_loss = 2.0 + 0.4 + 0.5
penetration_m = 15.0
im = 1.0
bw_dl = 20 * 10**6
nf_ue = 6.0
sinr_dl = 2.0

h_bs = 30.0
h_ms = 1.5
A = 46.3
B = 33.9

# MAPL_DL
thermal_noise_dl = -174 + 10 * math.log10(bw_dl)
rx_sens_ue = nf_ue + thermal_noise_dl + sinr_dl
mapl_dl = tx_power_bs - feeder_loss + ant_gain_bs + mimo_gain - im - penetration_m - rx_sens_ue

clutters = ["DU", "U", "SU", "RURAL", "ROAD"]
bs_dl_counts = []

s_1 = 44.9 - 6.55 * math.log10(f_mhz)
s_2 = (47.88 + 13.9 * math.log10(f_mhz) - 13.9 * math.log10(h_bs)) / math.log10(50)

for clutter in clutters:
    if clutter in ["DU", "U"]:
        a_h_ms = 3.2 * (math.log10(11.75 * h_ms)) ** 2 - 4.97
        l_clutter = 3.0 if clutter == "DU" else 0.0
    else:
        a_h_ms = (1.1 * math.log10(f_mhz)) * h_ms - (1.56 * math.log10(f_mhz) - 0.8)
        if clutter == "SU":
            l_clutter = -(2 * (math.log10(f_mhz / 28.0)) ** 2 + 5.4)
        elif clutter == "RURAL":
            l_clutter = -(4.78 * (math.log10(f_mhz)) ** 2 - 18.33 * math.log10(f_mhz) + 40.94)
        elif clutter == "ROAD":
            l_clutter = -(4.78 * (math.log10(f_mhz)) ** 2 - 18.33 * math.log10(f_mhz) + 35.94)

    const_part = A + B * math.log10(f_mhz) - 13.82 * math.log10(h_bs) - a_h_ms + l_clutter

    r_dl = 10 ** ((mapl_dl - const_part) / s_1)
    if r_dl < 1.0:
        r_dl = 10 ** ((mapl_dl - const_part) / s_2)

    s_site_dl = 1.95 * (r_dl ** 2)
    num_bs_dl = math.ceil(area_total / s_site_dl)
    bs_dl_counts.append(num_bs_dl)

    print(f"Тип местности: {clutter}, #БС_DL = {num_bs_dl}")

plt.figure()
plt.bar(clutters, bs_dl_counts)
plt.xlabel("Тип местности")
plt.ylabel("#БС_DL")
plt.grid()
plt.show()