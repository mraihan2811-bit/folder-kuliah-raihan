gaji_pokok = 300000
lembur = 3500
jam_kerja = 8

print(" ======================================== ")
print(" PROGRAM PERHITUNGAN GAJI KARYAWAN KONTRAK ")
print(" ======================================== ")

nama_karyawan  = input(" Masukan Nama Karyawan: ")

while True:
    golongan = input(" Masukan Golongan Karyawan (1/2/3): ")
    if golongan in ['1', '2', '3']:
        break
    else:
        print(" Input Golongan tidak valid, Harap Masuklah 1, 2, 3,")

while True:
    pendidikan = input("Masukkan Tingkat Pendidikan (SMA/D1/D3/S1):") .upper()
    if pendidikan in ['SMA', 'D1', 'D3', 'S1']:
        break
    else:
        print(" Input pendidikan tidak valid. Harap masukkan SMA, D1. D3, S1.")

try:
    jam_kerja = float(input("Masukkan Total Jam Kerja (per hari): "))
except ValueError:
    print("Input jam kerja tidak valid. Menggunakan 0 jam.")
    jam_kerja = 0

if golongan == '1':
    persentase_jabatan = 0.05  # 5%
elif golongan == '2':
    persentase_jabatan = 0.10  # 10%
elif golongan == '3':
    persentase_jabatan = 0.15  # 15%
else:
    persentase_jabatan = 0.00

tunjangan_jabatan = persentase_jabatan * gaji_pokok

if pendidikan == 'SMA':
    persentase_pendidikan = 0.025 # 2.5%
elif pendidikan == 'D1':
    persentase_pendidikan = 0.05  # 5%
elif pendidikan == 'D3':
    persentase_pendidikan = 0.20  # 20%
elif pendidikan == 'S1':
    persentase_pendidikan = 0.30  # 30%
else:
    persentase_pendidikan = 0.00

tunjangan_pendidikan = persentase_pendidikan * gaji_pokok

honor_lembur = 0

if jam_kerja > jam_kerja:
    kelebihan_jam = jam_kerja - jam_kerja
    honor_lembur = kelebihan_jam * lembur

total_gaji = gaji_pokok + tunjangan_jabatan + tunjangan_pendidikan + honor_lembur

print("\n=============================================")
print("             RINCIAN PENGGAJIAN              ")
print("=============================================")
print(" Nama Karyawan ", nama_karyawan )
print(f"Gaji Pokok                  : Rp {gaji_pokok:,.0f}".replace(",", "."))
print(f"Tunjangan Jabatan ({persentase_jabatan*100:.1f}%) : Rp {tunjangan_jabatan:,.0f}".replace(",", "."))
print(f"Tunjangan Pendidikan ({persentase_pendidikan*100:.1f}%) : Rp {tunjangan_pendidikan:,.0f}".replace(",", "."))
print(f"Honor Lembur                : Rp {honor_lembur:,.0f}".replace(",", "."))
print("---------------------------------------------")
print(f"TOTAL GAJI KARYAWAN         : Rp {total_gaji:,.0f}".replace(",", "."))
print("=============================================")        