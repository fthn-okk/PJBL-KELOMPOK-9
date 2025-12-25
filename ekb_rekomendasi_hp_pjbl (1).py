import pandas as pd

# Load dataset
url = "https://raw.githubusercontent.com/NabAkm/ekb-rekomendasi-hp/main/phone_dataset.xlsx"
df = pd.read_excel(url)

# Konversi kolom numerik
kolom_angka = ["price_idr", "ram", "back_camera", "battery"]
for col in kolom_angka:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("====================================================")
print(" SISTEM PAKAR REKOMENDASI SMARTPHONE (EKB PJBL)")
print("====================================================")

# Input fakta dari user
budget = int(input("Masukkan budget maksimal (Rp): "))
ram = int(input("Minimal RAM (GB): "))
kamera = int(input("Minimal kamera belakang (MP): "))
baterai = int(input("Minimal baterai (mAh): "))

# Inference Engine (Rule Base)
if budget <= 2000000 and ram >= 4 and kamera >= 8:
    kesimpulan = "Smartphone Entry Level"

elif budget <= 3000000 and ram >= 4 and baterai >= 4000:
    kesimpulan = "Smartphone untuk Pelajar"

elif budget <= 3500000 and ram >= 6 and baterai >= 4500:
    kesimpulan = "Smartphone Multimedia"

elif budget <= 3000000 and ram >= 6 and kamera >= 13:
    kesimpulan = "Smartphone Gaming Ringan"

elif budget <= 4500000 and ram >= 8 and kamera >= 48:
    kesimpulan = "Smartphone Gaming Menengah"

elif budget > 5000000 and ram >= 8 and kamera >= 50:
    kesimpulan = "Smartphone Gaming Berat"

elif kamera >= 64 and ram >= 6 and budget >= 4000000:
    kesimpulan = "Smartphone Kamera Fokus"

elif baterai >= 5000 and ram >= 6 and budget >= 3000000:
    kesimpulan = "Smartphone Baterai Tahan Lama"

elif ram >= 8 and baterai >= 4500 and budget >= 4000000:
    kesimpulan = "Smartphone Produktivitas"

else:
    kesimpulan = "Smartphone Tidak Direkomendasikan"

print("ANDA MEMILIH SMARTPHONE YANG...:")
print(">>", kesimpulan)

# Menampilkan contoh HP pendukung dari dataset
hasil = df[
    (df["price_idr"] <= budget) &
    (df["ram"] >= ram) &
    (df["back_camera"] >= kamera) &
    (df["battery"] >= baterai)
]

if not hasil.empty:
    print("REKOMENDASI SMARTPHONE UNTUK ANDA:")
    print(hasil[["company", "model", "ram", "back_camera", "battery", "price_idr"]].head(5))

print("\n====================================================")
print(" System build by : **** ")
print("====================================================")