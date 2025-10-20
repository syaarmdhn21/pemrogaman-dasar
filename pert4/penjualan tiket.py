#input
pembeli=input("Input Nama Pembeli : ")
no_hp=input("Input No. Handphone : ")
jurusan=input("Input Jurusan [SBY/BL/LMP] : ")
#PROSES
if jurusan=="SBY":
    namajurusan="SURABAYA"
    harga=300000
elif jurusan=="BL":
    namajurusan="BALI"
    harga=350000
else:
    namajurusan="LAMPUNG"
    harga=500000

# Input Jumlah Beli
jumlah=int(input("Masukan Jumlah Beli : "))

# proses potongan
if jumlah>=3 :
    potongan= (jumlah*harga) *0.1
else:
    potongan=0

total=(jumlah*harga)-potongan

# cetak hasil
print("----------------------------------------")
print("        PENJUALAN TIKET BUS             ")
print("----------------------------------------")
print("                 XYZ")
print("Nama Pembeli : "+str(pembeli))
print("No. Handphone : "+str(no_hp))
print("Kode Jurusan Yang Dipilih :"+str(jurusan))
print("Nama Kota Tujuan : "+str (namajurusan))
print("Harga : ",+(harga))
print("Jumlah Beli : ",+(jumlah))
print("----------------------------------------")
print("potongan yang didapat : ",+(potongan))
print("Total Bayar : ",+(total))
ubay=int(input("Masukan Uang Bayar : "))
uangkembali=ubay-total
print("Uang Kembali : ",+uangkembali)



