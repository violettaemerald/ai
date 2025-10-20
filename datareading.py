import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

data = pd.read_csv('nilai_siswa.csv', sep=';')
data.columns = data.columns.str.strip()
print(data.columns.to_list())

data.info()

data.head()

data.describe()
print(data.head())
print(repr(data.columns.tolist()))


print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

data.groupby('Matpel')['Nilai'].agg(['max', 'min'])

rata = data.groupby('Matpel') ['Nilai'].mean()
rata.plot(kind='bar')

plt.title('Rata-rata nilai per-matpel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai rata-rata')
plt.show()

sns.boxplot (x='Matpel', y='Nilai', data=data)
plt.title('Sebaran nilai per mata pelajaran')
plt.show()