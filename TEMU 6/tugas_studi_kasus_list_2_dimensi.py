matrix = [
      [1, 2, 3], 
      [4, 5, 6], 
      [7, 8, 9],
      [0]
]

# print(f"""baris pertama, kolom pertama adalah :
# {yl [0][0]}""")
# print(f"""baris pertama, kolom kedua  adalah :
# {yl [0][1]}""")
# print(f"""baris pertama, kolom ketiga adalah :
# {yl [0][2]}""")
# print(f"""baris ketiga, kolom ketiga adalah :
# {yl [2][2]}""")
# print(f"""baris keempat, kolom pertama adalah :
# {yl [3][0]}""")



# =================================

# for i, list in enumerate(yl, start=1) :
#     print(f"kolom { i } ada di index { i - 1 }")

urutan = ["pertama", "kedua", "ketiga", "keempat"]

input_angka = int(input("masukan pencarian angka : "))

for baris in range(len(matrix)) :
    for kolom in range(len(matrix[baris])) :
        if matrix[baris][kolom] == input_angka :
            print(f"angka {input_angka} ada di baris {baris} dan kolom {kolom}")
        # print(f"baris {urutan[baris]}, kolom {urutan[kolom]} adalah : {matrix[baris][kolom]}")