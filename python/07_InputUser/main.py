### INPUT USER

# Data yang dimasukkan pasti bertipe STRING
data = input("masukkan data = ") 
print("data user adalah = ", data, "---> bertipe : ", type(data))

## Jika kita ingin mengambil INT/FLOAT, maka bisa menggunakan operasi CASTING

# Casting ke INT
angka = int(input("masukkan angka = "))
print("angka user adalah = ", angka, "---> bertipe : ", type(angka))
# Casting ke float
desimal = float(input("masukkan angka desimal = "))
print(" aangka desimal user adalah = ", desimal, "---> bertipe : ", type(desimal))

# Khusus BOOLEAN harus dicasting ke INT dulu baru dicasting lagi ke BOOLEAN baru bisa kedetect
biner = bool(int(input("masukkan nilai biner = ")))
print(" angka desimal user adalah = ", biner, "---> bertipe : ", type(biner))
