def tambah (a, b):
    return a + b

def kurang (a,b):
    return a - b
    
def kali (a,b):
    return a * b
    
def bagi (a,b):
    return a / b
    
def pangkat (a,b):
    return a ** b

a = 5
b = 3

print("Hasil Tambah", a, "dengan", b, ":", tambah(a, b))
print("Hasil kurang", a, "dengan", b, ":", kurang(a, b))
print("Hasil kali", a, "dengan", b, ":", kali(a, b))
print("Hasil bagi", a, "dengan", b, ":", bagi(a, b))
print("Hasil pangkat", a, "dengan", b, ":", pangkat(a, b))