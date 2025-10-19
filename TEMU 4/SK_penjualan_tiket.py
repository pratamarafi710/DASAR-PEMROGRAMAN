# Input Data Pembeli
pembeli = input("Input Nama Pembeli : ")
no_hp = input("Input No. Handphone : ")
jurusan = input("Input Jurusan [SBY/BL/LMP] : ").upper()  # Diubah ke huruf besar agar lebih mudah dicek

# Proses menentukan jurusan dan harga tiket
if jurusan == "SBY":
    namajurusan = "Surabaya"
    harga = 300000
elif jurusan == "BL":
    namajurusan = "Bali"
    harga = 350000
elif jurusan == "LMP":
    namajurusan = "Lampung"
    harga = 500000
else:
    namajurusan = "Tidak Diketahui"
    harga = 0

# Input jumlah tiket yang dibeli
jumlah = int(input("Masukkan Jumlah Beli : "))

# Proses potongan harga
if jumlah >= 3:
    potongan = (jumlah * harga) * 0.1   # Diskon 10% jika beli 3 tiket atau lebih
else:
    potongan = 0

# Hitung total pembayaran
total = (jumlah * harga) - potongan

# Cetak hasil
print("------------------------------------")
print("          PENJUALAN TIKET BUS       ")
print("                 XYZ                 ")
print("------------------------------------")
print("Nama Pembeli       : ", pembeli)
print("No. Handphone      : ", no_hp)
print("Kode Jurusan       : ", jurusan)
print("Nama Kota Tujuan   : ", namajurusan)
print("Harga Tiket        : Rp", harga)
print("Jumlah Beli        : ", jumlah)
print("Potongan           : Rp", potongan)
print("------------------------------------")
print("Total Bayar        : Rp", total)
print("------------------------------------")

# Input uang pembayaran
ubay = int(input("Masukkan Uang Bayar : "))
uangkembali = ubay - total

# Cetak kembalian
print("Uang Kembali       : Rp", uangkembali)
print("------------------------------------")
print("Terima kasih telah membeli tiket di XYZ!")
