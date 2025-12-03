print("   GEROBAK FRIED CHICKEN")
print("------------------------------")
print("Kode  Jenis Potong  Harga")
print("------------------------------")
print(" D      Dada        Rp. 2500")
print(" P      Paha        Rp. 2000")
print(" S      Sayap       Rp. 1500")
print("------------------------------")

banyak_jenis = int(input("Banyak jenis : "))
jenis_potong = []
harga_satuan = []
banyak_beli = []
jumlah_harga = []

for i in range(banyak_jenis):
  print("Jenis Ke-", i+1)
  kode = input("Kode potong (D/P/S): ").upper()
  if kode == "D":
    jenis = "Dada"
    harga = 2500
  elif kode == "P":
    jenis = "Paha"
    harga = 2000
  elif kode == "S":
    jenis = "Sayap"
    harga = 1500
  else:
    jenis = "-"
    harga = 0
  banyak = int(input("Banyak Potong: "))
  total = harga * banyak
  jenis_potong.append(jenis)
  harga_satuan.append(harga)
  banyak_beli.append(banyak)
  jumlah_harga.append(total)
  
print()
print("GEROBAK FRIED CHICKEN")
print("-----------------------------------------------------")
print('''No.  Jenis      Harga      Banyak    Jumlah
    Potong      Satuan     Beli      Haega   ''')
print("-----------------------------------------------------")

total_bayar = 0
for i in range(banyak_jenis):
    print(f"{i+1:<3} {jenis_potong[i]:<13} Rp{harga_satuan[i]:<6} {banyak_beli[i]:<7} Rp{jumlah_harga[i]}")
    total_bayar += jumlah_harga[i]

pajak = total_bayar * 0.1
total_semua = total_bayar + pajak

print("-----------------------------------------------------")
print("Jumlah Bayar Rp", int(total_bayar))
print("Pajak 10%    Rp", int(pajak))
print("Total Bayar  Rp", int(total_semua))