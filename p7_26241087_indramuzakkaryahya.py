nama =input("Masukkan nama : ")
nim =input("Masukkan nim : ")

print("==========manipulasi string==========")

print("Nama : ", nama.upper())
print("Nama : ", nama.title())
print("Panjang nama : ", len(nama))
print("huruf pertama nama : ", nama[0])
print("huruf terakhir nama : ", nama[-1])
print("awal nim : ", nim[:2])
print("akhir nim : ", nim[-2:])
print("nim diulamgi : ", nim*2)