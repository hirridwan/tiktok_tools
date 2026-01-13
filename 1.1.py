import matplotlib.pyplot as plt
import numpy as np

# Data berdasarkan Opsi 1 (Idealis)
labels = ['Content', 'Reconstruction', 'Currere', 'Outcome', 
          'Live Experience', 'Reproduction', 'Planned activities', 'Mastery']
values = [3, 4, 5, 4, 5, 2, 4, 4] # Skor contoh

# Menutup loop agar grafik menyambung kembali ke titik awal
values += values[:1]
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
angles += angles[:1]

# Setup plot radar (spider chart)
fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))

# Mengatur posisi label agar sesuai arah jarum jam (seperti di lembar kerja)
ax.set_theta_offset(np.pi / 2) 
ax.set_theta_direction(-1)

# Gambar garis
ax.plot(angles, values, color='#1f77b4', linewidth=2, linestyle='solid')

# Arsir area (Fill)
ax.fill(angles, values, color='#1f77b4', alpha=0.4)

# Konfigurasi Label
ax.set_xticks(angles[:-1])
ax.set_xticklabels(labels, size=10)

# Konfigurasi Grid (0-5)
ax.set_rlabel_position(0)
plt.yticks([1, 2, 3, 4, 5], ["1", "2", "3", "4", "5"], color="grey", size=8)
plt.ylim(0, 5)

plt.title('Contoh Pengarsiran LK 1.1', size=14, y=1.1)
plt.show()