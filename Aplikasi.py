# Aplikasi Menghitung BMI dengan Perulangan & Data User

def hitung_bmi(berat, tinggi_cm):
    tinggi_m = tinggi_cm / 100
    bmi = berat / (tinggi_m ** 2)
    return bmi
    
data_user = {}  # menyimpan semua data dalam dictionary

while True:
    print("\n=== APLIKASI HITUNG BMI ===")

    nama = input("Masukkan nama: ")
    berat = float(input("Masukkan berat badan (kg): "))
    tinggi = float(input("Masukkan tinggi badan (m): "))

    bmi = hitung_bmi(berat, tinggi)

    # Simpan ke dictionary
    data_user[nama] = {
        "berat": berat,
        "tinggi": tinggi,
        "bmi": bmi
    }

    # Tampilkan hasil
    print(f"\nHasil untuk {nama}:")
    print(f"Berat badan : {berat} kg")
    print(f"Tinggi badan: {tinggi} m")
    print(f"Nilai BMI   : {bmi:.2f}")

    # Penilaian BMI
    if bmi < 18.5:
        print("Kategori    : Kekurangan berat badan")
    elif 18.5 <= bmi <= 24.9:
        print("Kategori    : Normal / Ideal")
    elif 25 <= bmi <= 29.9:
        print("Kategori    : Kelebihan berat badan")
    else:
        print("Kategori    : Obesitas")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        break

# Setelah selesai, tampilkan semua data user
print("\n=== DATA SEMUA USER ===")
for nama, data in data_user.items():
    print(f"{nama} -> Berat: {data['berat']} kg, Tinggi: {data['tinggi']} m, BMI: {data['bmi']:.2f}")