### SOAL NO 1

##  ------0+++++++5------8++++++11------
print("\nMASUKKAN NILAI X\nYANG MEMENUHI\n0 < X < 5 ATAU 8 < X < 11 ")
x = float(input("Masukkan nilai anda: "))

# 0 < X < 5
nilaiX1 = 0 < x < 5
print("Nilai X pada 0 < X < 5 yang anda masukkan:", nilaiX1)

# 8 < X < 11
nilaiX2 = 8 < x < 11
print("Nilai X pada 8 < X < 11 yang anda masukkan:", nilaiX2)

# GABUNGAN
Hasil = nilaiX1 or nilaiX2
print("Nilai x anda:", Hasil)
