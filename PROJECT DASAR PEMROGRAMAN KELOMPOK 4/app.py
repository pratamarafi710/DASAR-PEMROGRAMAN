barang = ["Roti Panggang", "Es Cokelat Jelly", "PAKET DEWA"]
harga = [6000, 8000, 12000]

while True:
    print("""
<======================= DEWASHOP =======================>

                SELAMAT DATANG DI DEWASHOP
                RASA DEWA, HARGA KAKI LIMA

                    PILIH ROLE ANDA :

         1. Pedagang     2. Pembeli     0. Keluar

<========================================================>
""")
    
    role = input("Masukkan role (1/2/0): ")
    if role == "0":
        print("Terima kasih sudah menggunakan Dewashop!")
        break
    if role == "1":
        print("""
==================== P E D A G A N G =====================
""")
        while True:
            print("\n===== LIST BARANG =====")
            for i in range(len(barang)):
                print(f"{i+1}. {barang[i]} - Rp{harga[i]}")

            print("\nAksi : ")
            print("1. Tambah barang")
            print("2. Hapus barang")
            print("0. Kembali ke menu login")

            aksi = input("Pilih aksi (1/2/0): ")

            if aksi == "1":
                nama_add = input("Nama barang: ")
                harga_add = int(input("Harga: "))
                barang.append(nama_add)
                harga.append(harga_add)
                print("\nBarang berhasil ditambahkan!")

            elif aksi == "2":
                hapus = int(input("Nomor barang yang dihapus: "))
                if 1 <= hapus <= len(barang):
                    barang.pop(hapus-1)
                    harga.pop(hapus-1)
                    print("\nBarang berhasil dihapus!")
                else:
                    print("Nomor barang tidak valid!")

            elif aksi == "0":
                print("\nKembali ke menu login...")
                break

            else:
                print("Aksi tidak valid!")

    elif role == "2":
        print("\n--- SELAMAT DATANG DI DEWASHOP ---")

        print("\n====================== MENU BARANG =======================")
        for i in range(len(barang)):
            print(f"{i+1}. {barang[i]} - Rp{harga[i]}")
        print("==========================================================")

        banyak_jenis = int(input("Masukkan berapa jenis barang: "))
        total = 0

        for i in range(banyak_jenis):
            print(f"\nJenis ke-{i+1}")
            
            pilih = int(input(f"Pilih nomor barang [1-{len(barang)}]: "))

            if 1 <= pilih <= len(barang):
                jumlah = int(input("Banyaknya: "))

                nama = barang[pilih-1]
                harga_barang = harga[pilih-1]

                subtotal = harga_barang * jumlah
                total += subtotal

                print(f"{nama} x {jumlah} = Rp{subtotal}")
            else:
                print("Nomor barang tidak valid!")

        print(f"\nTotal sebelum diskon: Rp{total}")

        if total > 100000:
            diskon = total * 0.1
            total -= diskon
            print("Diskon 10% diterapkan!")
        print(f"\nTotal yang harus dibayar: Rp{total}\n")
        while True:
            keluar = input("Tekan 0 untuk kembali ke menu login: ")
            if keluar == "0":
                break


    else:
        print("Role tidak valid!")
