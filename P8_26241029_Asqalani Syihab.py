nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
dua_digit = nim[-2:]  # mengambil dua digit terakhir dari NIM
angka = int(dua_digit)  # mengubah dua digit terakhir menjadi integer
print("=============ANALISIS NIM============")
print("Nama:", nama.title())
print("NIM:", nim)
print("Dua digit terakhir NIM:", dua_digit)
# TODO 1 : if-else untuk ganjil/genap
if angka % 2 == 0:
    print("Dua digit terakhir NIM adalah bilangan genap.")
else:
    print("Dua digit terakhir NIM adalah bilangan ganjil.") 
    
# TODO 2 : if-elif-else untuk angka >= 50
if angka >= 50:
    print("katagori angka  : 50 atau lebih")
else:
    print("katagori angka  : kurang dari 50")
print("=====================================")
