
import pandas as pd

# ==========================================
# 1. MEMBACA DATASET ASLI
# ==========================================

df = pd.read_excel("dataset/Dry_Bean_Dataset.xlsx")

print("=" * 60)
print("PEMBERSIHAN DATASET DRY BEAN")
print("=" * 60)

print(f"\nJumlah data awal: {len(df)}")

# ==========================================
# 2. MEMERIKSA KONDISI DATA
# ==========================================

print("\nJumlah missing value:")
print(df.isnull().sum().sum())

print("\nJumlah duplikat seluruh baris:")
print(df.duplicated().sum())

# ==========================================
# 3. MENGHAPUS DUPLIKAT IDENTIK
# ==========================================

df_clean = df.drop_duplicates().copy()

jumlah_dihapus = len(df) - len(df_clean)

print("\nHasil pembersihan:")
print(f"Jumlah data awal       : {len(df)}")
print(f"Jumlah data dibersihkan: {len(df_clean)}")
print(f"Jumlah data dihapus    : {jumlah_dihapus}")

# ==========================================
# 4. VALIDASI DATASET BERSIH
# ==========================================

print("\nJumlah duplikat tersisa:")
print(df_clean.duplicated().sum())

print("\nJumlah missing value tersisa:")
print(df_clean.isnull().sum().sum())

print("\nDistribusi kelas sebelum pembersihan:")
print(df["Class"].value_counts())

print("\nDistribusi kelas setelah pembersihan:")
print(df_clean["Class"].value_counts())

# ==========================================
# 5. MENYIMPAN DATASET BERSIH
# ==========================================

df_clean.to_excel(
    "dataset/Dry_Bean_Cleaned.xlsx",
    index=False
)

print("\n" + "=" * 60)
print("PEMBERSIHAN SELESAI")
print("=" * 60)

print("Dataset bersih berhasil disimpan.")
print("File: dataset/Dry_Bean_Cleaned.xlsx")
