import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.ticker as ticker

# Încărcarea și pregătirea datelor
df = pd.read_csv('sales_data_sample.csv', encoding='latin1')
df_2004 = df[df['YEAR_ID'] == 2004]

# Agregare 
pivot_df = df_2004.pivot_table(values='SALES', index='PRODUCTLINE', columns='QTR_ID', aggfunc='sum', fill_value=0)
trimestre = [f'Q{q}' for q in pivot_df.columns]
produse = pivot_df.index.tolist()

fig, ax = plt.subplots(figsize=(10, 6))

# PALETĂ COLORBLIND-SAFE (viridis)
cmap = plt.get_cmap('viridis')
culori = cmap(np.linspace(0, 0.9, len(produse)))

# Line chart pentru a arăta evoluția
for i, produs in enumerate(produse):
    ax.plot(trimestre, pivot_df.loc[produs].values, marker='o', linewidth=2.5, label=produs, color=culori[i])

# Formatarea axei Y pentru a arăta sumele în format ușor de citit (ex: $100K)
formatter = ticker.FuncFormatter(lambda x, pos: f'${x*1e-3:,.0f}K')
ax.yaxis.set_major_formatter(formatter)

# ETICHIETE CLARE & DESIGN CURAT
ax.set_title('Evoluția Vânzărilor Trimestriale pe Linii de Produse (Anul 2004)', fontsize=14, pad=15, loc='left')
ax.set_ylabel('Vânzări (USD)', fontsize=11)
ax.set_xlabel('Trimestru', fontsize=11)

# ETICĂ: Axa Y pornește de la 0
ax.set_ylim(0, pivot_df.values.max() * 1.1) 

# MINIMIZAREA "CHARTJUNK-ULUI" (Raport Cerneală-Date maximizat)
ax.grid(axis='y', linestyle='--', alpha=0.5) 
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Legendă clară
ax.legend(title='Linie de Produs', bbox_to_anchor=(1.05, 1), loc='upper left')

plt.tight_layout()
plt.show()