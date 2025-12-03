#variable yg berulang menggunakan List/matriks
list_merek_kendaraan=[]
list_harga_kendaraan=[]
list_jumlah_beli=[]
list_total=[]
ulang=3


for i in range(ulang):
    print ("data Ke - " + str(i+1))
    list_merek_kendaraan.append(input("Masukkan Merk Kendaraan : "))
    list_harga_kendaraan.append(int(input("Masukkan Harga Kendaraan : ")))
    list_jumlah_beli.append(int(input("Masukan Jumlah Beli : ")))

#harga = list_harga_kendaraan*list_jumlah_beli

#proses
for i in range(ulang):
    
    list_total.append(list_jumlah_beli[i] * list_harga_kendaraan[i])
    
#Cetak
print("=============================================================")
print("Merek Kendaraan Harga Kendaraan Jumlah Beli Total Bayar")
print("=============================================================")
for i in range(ulang):
    print ("%s \t %i \t\t %i \t\t\t %i" % (list_merek_kendaraan[i],list_harga_kendaraan[i],list_jumlah_beli[i],list_total[i]))
print("=============================================================")