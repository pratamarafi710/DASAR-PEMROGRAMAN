from data import barang

def menu_pedagang():
    while True:
        print("""
======================== MENU PEDAGANG =========================
""")
        print("""
========================= LIST  BARANG =========================
""")

        list_barang = list(barang.items())
        for i, (nama, harga) in enumerate(list_barang, start=1):
            print(f"{i}. {nama} - Rp{harga}")

        print("\nAksi:")
        print("1. Tambah barang")
        print("2. Hapus barang")
        print("9. Selesai")

        aksi = input("Pilih aksi: ")

        if aksi == "1":
            nama = input("Nama barang: ")
            harga_add = int(input("Harga: "))
            barang[nama] = harga_add
            print("Barang berhasil ditambahkan!")

        elif aksi == "2":
            hapus = int(input("Nomor barang yang dihapus: "))
            if 1 <= hapus <= len(list_barang):
                nama_hapus = list_barang[hapus - 1][0]
                del barang[nama_hapus]
                print("Barang berhasil dihapus!")
            else:
                print("Nomor barang tidak valid!")

        elif aksi == "9":
            break

        else:
            print("Aksi tidak valid!")