from data import barang

def menu_pembeli():
    print("""
======================== MENU  PEMBELI =========================
""")
    print("""
======================== DAFTAR  BARANG ========================
""")

    list_barang = list(barang.items())
    for i, (nama, harga) in enumerate(list_barang, start=1):
        print(f"{i}. {nama} - Rp{harga}")

    banyak_jenis = int(input("\nMasukkan jumlah jenis barang: "))
    total = 0

    for i in range(banyak_jenis):
        print(f"\nJenis ke-{i+1}")
        pilih = int(input("Pilih nomor barang: "))

        if 1 <= pilih <= len(list_barang):
            jumlah = int(input("Banyaknya: "))
            nama, harga = list_barang[pilih - 1]
            subtotal = harga * jumlah
            total += subtotal
            print(f"{nama} x {jumlah} = Rp{subtotal}")
        else:
            print("Nomor barang tidak valid!")

    print(f"\nTotal sebelum diskon: Rp{total}")

    if total > 100000:
        diskon = total * 0.1
        total -= diskon
        print("Diskon 10% diterapkan!")

    print(f"Total bayar: Rp{total}")
