# input nilai
nilai = int(input("Masukan Nilai: "))
# Proses
if nilai >= 80 and 100:
    print("Anda Mendapatkan Nilai A")
elif nilai >= 70 and 79:
    print("Anda Mendapatkan Nilai B")
elif nilai >= 60 and 69:
    print("Anda Mendapatkan Nilai C")
elif nilai >= 31 and 59:
    print("Anda Mendapatkan Nilai D")
else:
    print("Anda Mendapatkan Nilai E")