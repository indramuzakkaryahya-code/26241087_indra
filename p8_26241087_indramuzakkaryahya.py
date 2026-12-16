Nama = input("Masukkan nama : ")
Nim = input("Masukkan nim : ")

print("==========analisis nim==========")
dua_digit = Nim[-2:]
angka = int(dua_digit)
print("Nama : ", Nama.title())
print("Nim : ", Nim)
print("Dua digit terakhir nim : ", dua_digit)
if angka % 2 == 0:
    print("jenis bilangan : genap")
else:
    print("jenis bilangan : ganjil")
    if angka >=50:
        print("kategori angka :  50,")
    else:
        print("kategori angka : kurang dari 50")
