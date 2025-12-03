print("""       
       GEROBAK FRIED CHICKEN
-----------------------------------
  Kode    Jenis Potong   Harga
-----------------------------------
   D           DADA       Rp. 2500
   P           PAHA       Rp. 2000
   S           SAYAP      Rp. 1500
-----------------------------------
""")

banyak_jenis = int(input("Masukkan banyak jenis yang dibeli : "))
total_semua = 0

for i in range(banyak_jenis):
    print(f"\nJenis ke-{i+1}")
    kode_potong = input("Kode potong [D/P/S]: ").upper()
    banyak_potong = int(input("Banyak potong: "))

    if kode_potong == "D":
        harga = 2500
        jenis = "Dada"
    elif kode_potong == "P":
        harga = 2000
        jenis = "Paha"
    elif kode_potong == "S":
        harga = 1500
        jenis = "Sayap"
    else:
        print("Data yang anda masukan salah, silakan ulangi lagi")
        continue

    jumlah_bayar = harga * banyak_potong
    pajak = jumlah_bayar * 0.10
    total_bayar = jumlah_bayar + pajak

    print(f"{jenis} x {banyak_potong} = Rp{jumlah_bayar} + Pajak 10% = Rp{total_bayar}")
    total_semua += total_bayar 

print(f"TOTAL SEMUA BAYAR : Rp{total_semua}")
