nama = input("Nama: ")
nim = input("NIM: ")
nilai = float(input("Nilai Akhir: "))
kehadiran = float(input("Kehadiran : "))

if nilai >= 90:
    huruf = "A"
elif nilai >= 80:
    huruf = "B"
elif nilai >= 70:
    huruf = "C"
else:
    huruf = "D"
if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("======HASIL PENILAIAN======")
print(f"Nama: {nama}")
print(f"NIM: {nim}")
print(f"Nilai Akhir: {nilai}")
print(f"Kehadiran: {kehadiran}%")
print(f"Grade: {huruf}")
print(f"Status: {status}")