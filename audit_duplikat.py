
import pandas as pd

# ==========================================
# 1. MEMBACA DATASET ASLI
# ==========================================

df = pd.read_excel("dataset/Dry_Bean_Dataset.xlsx")

print("=" * 60)
print("AUDIT DATA DUPLIKAT DATASET DRY BEAN")
print("=" * 60)

# ==========================================
# 2. AUDIT DUPLIKAT SELURUH BARIS
# ==========================================

jumlah_duplikat = df.duplicated().sum()

print("\n[1] AUDIT DUPLIKAT SELURUH BARIS")

print(f"Jumlah seluruh data       : {len(df)}")
print(f"Jumlah data duplikat      : {jumlah_duplikat}")
print(f"Jumlah data unik          : {len(df.drop_duplicates())}")

# Menampilkan seluruh baris yang terindikasi duplikat
data_duplikat = df[df.duplicated(keep=False)]

print("\nData yang terindikasi duplikat:")
print(data_duplikat)

# ==========================================
# 3. AUDIT DUPLIKAT BERDASARKAN KELAS
# ==========================================

print("\n[2] JUMLAH DUPLIKAT BERDASARKAN KELAS")

duplikat_per_kelas = data_duplikat["Class"].value_counts()

print(duplikat_per_kelas)

# ==========================================
# 4. AUDIT DUPLIKAT BERDASARKAN FITUR
# ==========================================

print("\n[3] AUDIT DUPLIKAT BERDASARKAN FITUR")

# Memisahkan fitur dari label
fitur = df.drop(columns=["Class"])

# Mencari baris dengan fitur identik
duplikat_fitur = df[fitur.duplicated(keep=False)]

print("\nData dengan fitur identik:")
print(duplikat_fitur)

# Menghitung jumlah label unik dalam setiap kelompok fitur
jumlah_label_per_kelompok = (
    df.groupby(list(fitur.columns), dropna=False)["Class"]
    .nunique()
)

print("\nJumlah kelompok berdasarkan banyaknya label unik:")

print(jumlah_label_per_kelompok.value_counts().sort_index())

# ==========================================
# 5. MEMERIKSA KONFLIK LABEL
# ==========================================

print("\n[4] PEMERIKSAAN KONFLIK LABEL")

# Kelompok fitur yang memiliki lebih dari satu label
konflik_label = jumlah_label_per_kelompok[
    jumlah_label_per_kelompok > 1
]

print("Jumlah kelompok fitur dengan label berbeda:",
      len(konflik_label))

if len(konflik_label) > 0:
    print("\nKelompok fitur yang memiliki konflik label:")

    indeks_konflik = pd.MultiIndex.from_tuples(
        konflik_label.index,
        names=fitur.columns
    )

    data_konflik = (
        df.set_index(list(fitur.columns))
        .loc[indeks_konflik]
        .reset_index()
    )

    print(data_konflik)
else:
    print("Tidak ditemukan konflik label.")

# ==========================================
# 6. MEMERIKSA FREKUENSI KELOMPOK FITUR IDENTIK
# ==========================================

print("\n[5] FREKUENSI KELOMPOK FITUR IDENTIK")

# Menghitung jumlah kemunculan setiap kombinasi fitur
frekuensi_duplikat = (
    df.groupby(list(fitur.columns), dropna=False)
    .size()
)

# Mengambil kelompok yang muncul lebih dari satu kali
kelompok_berulang = frekuensi_duplikat[
    frekuensi_duplikat > 1
]

print("\nFrekuensi kemunculan kelompok fitur identik:")

print(
    kelompok_berulang.value_counts()
    .sort_index()
)

print("\nJumlah kelompok fitur yang berulang:",
      len(kelompok_berulang))

print("Jumlah baris tambahan akibat pengulangan:",
      int((kelompok_berulang - 1).sum()))

# ==========================================
# 7. MENYIMPAN HASIL AUDIT
# ==========================================

data_duplikat.to_excel(
    "dataset/data_duplikat.xlsx",
    index=False
)

print("\n" + "=" * 60)
print("AUDIT SELESAI")
print("=" * 60)

print("Data duplikat berhasil disimpan.")
print("File: dataset/data_duplikat.xlsx")
