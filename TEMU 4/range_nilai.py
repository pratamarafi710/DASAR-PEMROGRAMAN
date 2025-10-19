nilai = int(input("Masukkan nilai Anda: "))

if nilai >= 80 and nilai <= 100:
    grade = "A"
elif nilai >= 70 and nilai <= 79:
    grade = "B"
elif nilai >= 60 and nilai <= 69:
    grade = "C"
elif nilai >= 31 and nilai <= 59:
    grade = "D"
elif nilai >= 0 and nilai <= 30:
    grade = "E"
else:
    grade = "Nilai tidak valid"


print("Nilai Anda adalah", nilai, end=" ")
print("dengan grade:", grade)
