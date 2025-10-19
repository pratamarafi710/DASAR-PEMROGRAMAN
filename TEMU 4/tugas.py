# Program: Hitung Gaji Karyawan PT. DINGIN DAMAI
# Deskripsi:
# Program ini menghitung total gaji karyawan berdasarkan:
# - Golongan (menentukan tunjangan jabatan)
# - Pendidikan (menentukan tunjangan pendidikan)
# - Jam kerja (menentukan honor lembur)

# ------------------------------
# Input Data Karyawan
# ------------------------------
nama = input("Masukkan nama karyawan: ")
golongan = int(input("Masukkan golongan (1/2/3): "))
pendidikan = input("Masukkan pendidikan (SMA/D1/D3/S1): ")
jam_kerja = int(input("Masukkan jumlah jam kerja hari ini: "))

# ------------------------------
# Gaji Pokok (tetap untuk semua karyawan)
# ------------------------------
gaji_pokok = 300000

# ------------------------------
# Hitung Tunjangan Jabatan
# ------------------------------
# Golongan 1 = 5%, Golongan 2 = 10%, Golongan 3 = 15%
if golongan == 1:
    tunjangan_jabatan = 0.05 * gaji_pokok
elif golongan == 2:
    tunjangan_jabatan = 0.10 * gaji_pokok
elif golongan == 3:
    tunjangan_jabatan = 0.15 * gaji_pokok
else:
    tunjangan_jabatan = 0
    print("Golongan tidak dikenal, tunjangan jabatan = 0")

# ------------------------------
# Hitung Tunjangan Pendidikan
# ------------------------------
# SMA = 2.5%, D1 = 5%, D3 = 20%, S1 = 30%
if pendidikan.upper() == "SMA":
    tunjangan_pendidikan = 0.025 * gaji_pokok
elif pendidikan.upper() == "D1":
    tunjangan_pendidikan = 0.05 * gaji_pokok
elif pendidikan.upper() == "D3":
    tunjangan_pendidikan = 0.20 * gaji_pokok
elif pendidikan.upper() == "S1":
    tunjangan_pendidikan = 0.30 * gaji_pokok
else:
    tunjangan_pendidikan = 0
    print("Pendidikan tidak dikenali, tunjangan pendidikan = 0")

# ------------------------------
# Hitung Honor Lembur
# ------------------------------
# Jam kerja normal = 8 jam, selebihnya dihitung Rp 3.500/jam
if jam_kerja > 8:
    lembur = (jam_kerja - 8) * 3500
else:
    lembur = 0

# ------------------------------
# Hitung Total Gaji
# ------------------------------
total_gaji = gaji_pokok + tunjangan_jabatan + tunjangan_pendidikan + lembur

# ------------------------------
# Tampilkan Hasil Akhir
# ------------------------------
print("\n=== HASIL PERHITUNGAN GAJI KARYAWAN ===")
print("Nama Karyawan        :", nama)
print("Golongan             :", golongan)
print("Pendidikan           :", pendidikan.upper())
print("Gaji Pokok           : Rp", gaji_pokok)
print("Tunjangan Jabatan    : Rp", tunjangan_jabatan)
print("Tunjangan Pendidikan : Rp", tunjangan_pendidikan)
print("Honor Lembur         : Rp", lembur)
print("-----------------------------------------")
print("Total Gaji Diterima  : Rp", total_gaji)
