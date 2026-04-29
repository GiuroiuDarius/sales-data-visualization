import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Încărcarea și pregătirea datelor
df = pd.read_csv('sales_data_sample.csv', encoding='latin1')
df_2004 = df[df['YEAR_ID'] == 2004]

# Agregăm vânzările pe produs și trimestru
pivot_df = df_2004.pivot_table(values='SALES', index='PRODUCTLINE', columns='QTR_ID', aggfunc='sum', fill_value=0)

trimestre = [f'Q{q}' for q in pivot_df.columns]
produse = pivot_df.index.tolist()
date_vanzari = pivot_df.values

fig = plt.figure(figsize=(12, 7))
ax = fig.add_subplot(111, projection='3d')

culori_bad = ['#FF0000', '#00FF00', '#CC0000', '#00CC00', '#990000', '#009900', '#FF3333']

xpos, ypos = np.meshgrid(np.arange(len(trimestre)), np.arange(len(produse)))
xpos = xpos.flatten()
ypos = ypos.flatten()

baza_trunchiata = 50000
zpos = np.zeros_like(xpos) + baza_trunchiata 
dx = 0.5 * np.ones_like(zpos)
dy = 0.5 * np.ones_like(zpos)
dz = date_vanzari.flatten() - baza_trunchiata
dz[dz < 0] = 0

for i in range(len(xpos)):
    ax.bar3d(xpos[i], ypos[i], zpos[i], dx[i], dy[i], dz[i], color=culori_bad[i%len(produse)], shade=True)

# CHARTJUNK EXCESIV
ax.set_facecolor('#FFFF00')
ax.xaxis._axinfo["grid"]['color'] = 'magenta'
ax.xaxis._axinfo["grid"]['linewidth'] = 3
ax.set_title("!!! SUPER VÂNZĂRI 2004 !!!", fontsize=25, fontweight='bold', color='blue', rotation=15)

# Omiterea voită a etichetelor explicite pe axa Z
ax.set_xticks(np.arange(len(trimestre)))
ax.set_xticklabels(trimestre)
ax.set_yticks(np.arange(len(produse)))
ax.set_yticklabels(produse)

plt.show()