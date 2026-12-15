nama = input("Masukkan nama : "). strip()
nim = input("Masukkan nim : ").strip()

print("======== manipulasi string ========")
# 1. tampilkan nama dalam huruf kapital semua
print("Nama   kapital:", nama.upper())
# 2. tamilkan nama dengan title()
print("Nama   title  :", nama.title())
# 3. hitung panjang nama
print("Panjang nama  :", str(len(nama)))
# 4. tampilkan huruf pertama dan terakhir nama
print("Huruf pertama:", nama[0])
print("Huruf terakhir:", nama[-1])  
# 5. ambil dua karakter awal dan akhir nim 
print("Dua karakter awal nim:", nim[:2])
print("Dua karakter akhir nim:", nim[-2:])  
# 6. ulangi nim sebanyak dua kali
print("Nim diulang 2x:", nim * 2)   
print("=======================")
