print("========Tugas Pertemuan 4========")

Nama_Karyawan = input('Nama Karyawan : ')
Gol_Jabatan = input('Pilih Jabatan [1/2/3] : ')
Pendidikan = input ('Pilih Pendidikan [SMA/D1/D3/S1] : ').upper()
Jam_Kerja = int(input('Masukan jam kerja : '))

gaji_pokok = 300000
tunj_jabatan = 0 # inisialisasi awal
tunj_pendidikan = 0
lembur = 0 

# Hitung tunjangan jabatan
if Gol_Jabatan == "1" : 
    tunj_jabatan = 0.05 * gaji_pokok
elif Gol_Jabatan == "2" : 
    tunj_jabatan = 0.10 * gaji_pokok
elif Gol_Jabatan == "3" : 
    tunj_jabatan = 0.15 * gaji_pokok
else:
    tunj_jabatan = 0
    print("Golongan Jabatan Tidak Valid")

# Hitung tunjangan pendidikan
if Pendidikan == "SMA" : 
    tunj_pendidikan = 0.025 * gaji_pokok # Sekarang menggunakan variabel baru
elif Pendidikan == "D1" : 
    tunj_pendidikan = 0.05 * gaji_pokok
elif Pendidikan == "D3" : 
    tunj_pendidikan = 0.20 * gaji_pokok
elif Pendidikan == "S1" : 
    tunj_pendidikan = 0.30 * gaji_pokok
else: 
    tunj_pendidikan = 0
    print('Pendidikan Tidak Valid')

# Hitung lembur
if Jam_Kerja > 8 : 
    lembur = (Jam_Kerja - 8) * 3500

# Hitung total gaji dengan benar
total_gaji = gaji_pokok + tunj_jabatan + tunj_pendidikan + lembur

print("======================================")
print("Nama Karyawan : ", Nama_Karyawan)
print("Golongan Jabatan : ", Gol_Jabatan)
print("Pendidikan : ", Pendidikan)
print("Jam Kerja : ", Jam_Kerja)
print("Gaji POKOK : ", gaji_pokok)
print("Tunjangan Jabatan : ", tunj_jabatan) # Sekarang benar
print("Tunjangan Pendidikan : ", tunj_pendidikan)
print("Lembur : ", lembur)
print("Total Gaji : ", total_gaji)


