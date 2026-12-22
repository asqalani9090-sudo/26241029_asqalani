nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai akhir: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

# tugas 1 : if-elif-else -> simpan nilai huruf A /B / C / D / E
if nilai >= 85:
    huruf = "A"     
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"
    
# tugas 2 : satu if-else dengan operator and
#kedua syarat : nilai >= 70 dan kehadiran >= 80
if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"
    
# tugas 3 tampilkan laporan hasil dengan print()
print("=========HASIL AKADEMIK=========")
print("Nama:", nama.title())
print("NIM:", nim)
print("Nilai Akhir:", nilai)
print("Kehadiran:", kehadiran, "%")
print("Predikat:", huruf)
print("Status:", status)
print("================================")
