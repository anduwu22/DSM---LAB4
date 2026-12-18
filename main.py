import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# ddate
z_ref = 10.0
z = 115.0  #inaltimea noastra
z0 = 0.3 #din lab anterior
nume_coloane = ['An', 'Luna', 'Zi', 'Ora', 'U', 'V']
df = pd.read_csv('D1.1. Componente vant (u si v).dat', comment='%', sep=r'\s+', names=nume_coloane)

#calcul pentru 10m

df['V10'] = np.sqrt(df['U']**2 + df['V']**2)
df['Directie'] = (np.degrees(np.arctan2(-df['U'], -df['V'])) + 360) % 360

df['V115'] = df['V10'] * (np.log(z / z0) / np.log(z_ref / z0)) # viteza la 115m

#calcul statistic 115m

media = df['V115'].mean() #mediu
mediana = df['V115'].median() #median
abatere_std = df['V115'].std() #abatere standard
minim = df['V115'].min()
maxim = df['V115'].max()
percentila_90 = np.percentile(df['V115'], 90)
print('--- Indicatori statistici la 115 m ---')
print('Media:', round(media, 2), 'm/s')
print('Mediana:', round(mediana, 2), 'm/s')
print('Abaterea standard:', round(abatere_std, 2), 'm/s')
print('Minim:', round(minim, 2), 'm/s')
print('Maxim:', round(maxim, 2), 'm/s')
print('Percentila 90:', round(percentila_90, 2), 'm/s')

#plotul la grafice
#fig 1
plt.figure(figsize=(10, 4))
plt.plot(df['V115'])
plt.title('Viteza vantului la 115 m (tot anul 2012)')
plt.xlabel('Ora din an')
plt.ylabel('Viteza [m/s]')
plt.grid(True)
plt.savefig('figura1.png')

#fig2

plt.figure(figsize=(10, 4))
plt.plot(df['V115'].head(240), label='115 m')
plt.plot(df['V10'].head(240), label='10 m')
plt.title('Comparatie viteza vant 10 m vs 115 m (primele 10 zile)')
plt.xlabel('Ora')
plt.ylabel('Viteza [m/s]')
plt.legend()
plt.grid(True)
plt.savefig('figura2.png')

#fig 3

medii_lunare = df.groupby('Luna')['V115'].mean()
plt.figure(figsize=(8, 4))
plt.bar(medii_lunare.index, medii_lunare.values)
plt.title('Viteza medie lunara la 115 m')
plt.xlabel('Luna (1-12)')
plt.ylabel('Viteza medie [m/s]')
plt.grid(True)
plt.savefig('figura3.png')

#fig 4

plt.figure(figsize=(8, 4))
plt.hist(df['V115'], bins=20, edgecolor='black')
plt.title('Histograma vitezei vantului la 115 m')
plt.xlabel('Viteza [m/s]')
plt.ylabel('Frecventa (numar de ore)')
plt.grid(True)
plt.savefig('figura4.png')

#fig 5

plt.figure(figsize=(8, 4)) #in inch??
plt.hist(df['Directie'], bins=16, edgecolor='black')
plt.title('Distributia directiei vantului (0=N, 90=E, 180=S, 270=V)')
plt.xlabel('Directia [grade]')
plt.ylabel('Frecventa (numar de ore)')
plt.grid(True)
plt.savefig('figura5.png')

plt.show()