nis = input("Masukan NIS anda : ")
nama =  input ("Masukan Nama anda : ")
jurusan = input ("Masukan jurusan anda (SI / SIA) : ")
harga_SI = 2400000
harga_SIA = 2000000

#PROSES

print ("NIS : ", nis)
print ("Nama anda adalah : ", nama)

if jurusan.upper() == "SI" :
    print ("""KODE JURUSAN : SI
           NAMA PRODI : SISTEM INFORMASI
           HARGA : """ ,harga_SI)
elif jurusan.upper() == "SIA" :
    print ("""KODE JURUSAN : SIA
           NAMA PRODI : SISTEM INFORMASI AKUNTANSI
           HARGA : """, harga_SIA)
else :
    print("Data anda tidak valid")
