## OPERASI KOMPARASI

# ---> Setiap hasil dari operasi komparasi adalah BOOLEAN
# ---> >, <, >=, <=, ==, !=, is, is not

a = 4
b = 2

# LEBIH BESAR DARI >
print("============== LEBIH BESAR DARI (>)")
hasil = a > 3
print(a, '>', 3, '=', hasil)
hasil = b > 3
a = 4
print(b, '>', 3, '=', hasil)
hasil = a > 2
print(a, '>', 2, '=', hasil)
hasil = b > 2
print(b, '>', 2, '=', hasil)

# LEBIH KECIL DARI <
print("============== LEBIH KECIL DARI (<)")
hasil = a < 3
print(a, '<', 3, '=', hasil)
hasil = b < 3
print(b, '<', 3, '=', hasil)
hasil = a < 2
print(a, '<', 2, '=', hasil)
hasil = b < 2
print(b, '<', 2, '=', hasil)

# LEBIH BESAR SAMA DENGAN >=
print("============== LEBIH BESAR SAMA DENGAN (>=)")
hasil = a >= 3
print(a, '>=', 3, '=', hasil)
hasil = b >= 3
print(b, '>=', 3, '=', hasil)
hasil = a >= 2
print(a, '>=', 2, '=', hasil)
hasil = b >= 2
print(b, '>=', 2, '=', hasil)

# LEBIH KECIL SAMA DENGAN <=
print("============== LEBIH KECIL SAMA DENGAN (<=)")
hasil = a <= 3
print(a, '<=', 3, '=', hasil)
hasil = b <= 3
print(b, '<=', 3, '=', hasil)
hasil = a <= 2
print(a, '<=', 2, '=', hasil)
hasil = b <= 2
print(b, '<=', 2, '=', hasil)

# SAMA DENGAN ==
print("============== SAMA DENGAN (==)")
hasil = a == 3
print(a, '==', 3, '=', hasil)
hasil = b == 3
print(b, '==', 3, '=', hasil)
hasil = a == 2
print(a, '==', 2, '=', hasil)
hasil = b == 2
print(b, '==', 2, '=', hasil)

# TIDAK SAMA DENGAN <=
print("============== TIDAK SAMA DENGAN (!=)")
hasil = a != 3
print(a, '!=', 3, '=', hasil)
hasil = b != 3
print(b, '!=', 3, '=', hasil)
hasil = a != 2
print(a, '!=', 2, '=', hasil)
hasil = b != 2
print(b, '!=', 2, '=', hasil)

## 'is' SEBAGAI KOMPARASI ONJECT IDENTITY
print("============== OBJECT IDENTITY (is)")
x = 5 #----> Ini adalah assignment membuat object
y = 5
print('nilai x:', x,',id:', hex(id(x)))
print('nilai y:', y,',id:', hex(id(y)))
hasil = x is y
print(x, 'is', y, '=', hasil)

x = 5 #----> Ini adalah assignment membuat object
y = 6
print('nilai x:', x,',id:', hex(id(x)))
print('nilai y:', y,',id:', hex(id(y)))
hasil = x is y
print(x, 'is', y, '=', hasil)

print("============== OBJECT IDENTITY (is not)")
x = 5 #----> Ini adalah assignment membuat object
y = 5
print('nilai x:', x,',id:', hex(id(x)))
print('nilai y:', y,',id:', hex(id(y)))
hasil = x is not y
print(x, 'is not', y, '=', hasil)

x = 5 #----> Ini adalah assignment membuat object
y = 6 # id dari y akan berbeda karena nilainya berbeda dan disimpan di memori yg beda
print('nilai x:', x,',id:', hex(id(x)))
print('nilai y:', y,',id:', hex(id(y))) 
hasil = x is not y
print(x, 'is not', y, '=', hasil)