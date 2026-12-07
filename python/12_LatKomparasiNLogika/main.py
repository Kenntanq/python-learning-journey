# Latihan Logika dan Komparasi
# Membuat Gabungan Area Rentan dari Angka

## ++++++++++3-----------10++++++++++

inputUser = float(input("\nMasukkan angka\nKURANG DARI 3 ATAU LEBIH DARI 10 : "))

# ++++++++++3---------------
# ---> MEMERIKSA APAKAH KURANG DARI 3
KurangDari = inputUser < 3
print("Nilai kurang dari 3:", KurangDari)

# ---------10+++++++++++++++
# ---> MEMERIKSA APAKAH LEBIH DARI 10
LebihDari = inputUser > 10
print("Nilai lebih dari 10:", LebihDari)

# ++++++++++3-----------10++++++++++
# ---> GABUNGAN KEDUANYA
Hasil = KurangDari or LebihDari
print("Angka yang anda masukkan:", Hasil)

print("\n",30*"=")
## ----------3+++++++++++10----------
# KASUS IRISAN
inputUser = float(input("\nMasukkan angka\nLEBIH DARI 3 DAN KURANG DARI 10 : "))

# --------3+++++++++++
# ---> MEMERIKSA APAKAH LEBIH DARI 3
LebihDari = inputUser > 3
print("Nilai lebih dari 3:", LebihDari)

# ++++++++10-----------
# ---> MEMERIKSA APAKAH NILAI KURANG DARI 10
KurangDari = inputUser < 10
print("Nilai kurang dari 10:", KurangDari)

# ----------3+++++++++++10----------
Hasil = LebihDari and KurangDari
print("Angka yang anda masukkan:", Hasil)
