# Meminta input dua angka dari pengguna
nilai1 = int(input("Masukan Nilai Pertama : "))
nilai2 = int(input("Masukan Nilai Kedua   : "))

# Operasi penjumlahan (+)
penjumlahan = nilai1 + nilai2
print(nilai1, "+", nilai2, "=", penjumlahan)

# Operasi pengurangan (-)
pengurangan = nilai1 - nilai2
print(nilai1, "-", nilai2, "=", pengurangan)

# Operasi perkalian (*)
perkalian = nilai1 * nilai2
print(nilai1, "x", nilai2, "=", perkalian)

# Operasi pembagian (/) -> hasil berupa bilangan desimal (float)
pembagian = nilai1 / nilai2
print(nilai1, "/", nilai2, "=", pembagian)

# Operasi pemangkatan (**) -> menghitung nilai1 pangkat nilai2
pemangkatan = nilai1 ** nilai2
print(nilai1, "**", nilai2, "=", pemangkatan)

# Operasi pembagian bulat (//) -> hasilnya dibulatkan ke bawah (integer)
pembagian_bulat = nilai1 // nilai2
print(nilai1, "//", nilai2, "=", pembagian_bulat)

# Operasi modulus (%) -> sisa hasil pembagian
modulus = nilai1 % nilai2
print(nilai1, "%", nilai2, "=", modulus)
