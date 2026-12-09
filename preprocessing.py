
import pandas as pd

# Membaca dataset asli
df = pd.read_excel("dataset/Dry_Bean_Dataset.xlsx")

# Menampilkan 5 data pertama
print(df.head())

# Menampilkan ukuran dataset
print("\nUkuran dataset:", df.shape)

# Mengecek data kosong
print("\nJumlah data kosong:")
print(df.isnull().sum())

# Mengecek data duplikat
print("\nJumlah data duplikat:")
print(df.duplicated().sum())

# Menampilkan nama kolom
print("\nNama kolom:")
print(df.columns.tolist())

# Memisahkan fitur dan label
X = df.drop(columns=["Class"])
y = df["Class"]

# Menampilkan jumlah fitur dan label
print("\nJumlah fitur:", X.shape[1])
print("Jumlah data:", X.shape[0])
print("Jumlah kelas:", y.nunique())

# Menampilkan nama kelas
print("\nJenis kacang:")
print(y.unique())

# Memeriksa distribusi kelas
print("\nDistribusi kelas:")
print(y.value_counts())
