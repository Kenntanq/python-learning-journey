### SOAL NO 2

## ++++++0------5++++++8------11++++++
print("MASUKKAN NILAI\nYANG MEMENUHI\nX < 0 ATAU 5 < X < 8 ATAU 11 < X")
iUser = float(input("Masukkan nilai anda: "))

#+++++++0=======
nilaiX1 = iUser < 0
print("Nilai anda: ", nilaiX1)

#------5++++++8------
nilaiX2 = 5 < iUser < 8
print("Nilai anda: ", nilaiX2)

#------11+++++++
nilaiX3 = iUser > 11
print("Nilai anda: ", nilaiX3)

# GABUNGAN
Hasil = nilaiX1 or nilaiX2 or nilaiX3
print("Nilai anda adalah: ", Hasil)

