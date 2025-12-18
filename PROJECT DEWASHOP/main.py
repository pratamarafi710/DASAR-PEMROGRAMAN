from data import *
from pedagang import menu_pedagang
from pembeli import menu_pembeli

while True:

    while True:
        print("""
<======================= LOGIN DEWASHOP =======================>

                            1.  LOGIN
                            0.  KELUAR

<==============================================================>
""")

        menu_login = input("Pilih menu (1/0): ")

        if menu_login == "0":
            print("Program dihentikan.")
            exit()

        elif menu_login == "1":
            username = input("Username (HURUF BESAR): ")
            password = input("Password: ")

            if username != username.upper():
                print("Username harus HURUF BESAR!")
                continue

            if username == usn_pedagang and password == pw_pedagang:
                print("Login sebagai PEDAGANG berhasil!")
                role = "1"
                break

            elif username == usn_pembeli and password == pw_pembeli:
                print("Login sebagai PEMBELI berhasil!")
                role = "2"
                break

            else:
                print("Username atau Password salah!")

        else:
            print("Menu tidak valid!")

    if role == "1":
        menu_pedagang()

    elif role == "2":
        menu_pembeli()

    print("""
1. Kembali ke Menu Login
0. Logout (Keluar Program)
""")
    pilih = input("Pilih: ")
    if pilih == "0":
        print("Terimakasih Telah Menggunakan DEWASHOP")
        break
