# OPERASI ARITMATIKA

a = 13
b = 2

# Operasi Tambah +
hasil = a + b
print(a,"+", b, "=", hasil)
# Operasi Kurang -
hasil = a - b
print(a,"-", b, "=", hasil)
# Operasi Perkalian *
hasil = a * b
print(a,"*", b, "=", hasil)
# Operasi Pembagian /
hasil = a / b
print(a,"/", b, "=", hasil)
# Operasi Eksponen (Pangkat) **
hasil = a ** b
print(a,"**", b, "=", hasil)
# Operasi MOdulus %
hasil = a % b
print(a,"%", b, "=", hasil) # Sisa dari pembagian
# Operasi Floor Divison //
hasil = a // b
print(a,"%", b, "=", hasil) # Kebalikan dari modulus/desimal dari suatu nilai yang dibulatkan ke bawah

## PRIORITAS OPERASIONAL (Operational Precendence)
"""
    1. ( )
    2. Exponen
    3. Perkalian, pembagian, modulus, floor division
    4. Pertambahan, pengurangan

"""
x = 5
y = 4
z = 2

hasil = x * y + x / z ** y - z % z // y
print(x,"*",y,"+",x,"/",z,"**",y,"-",z,"%",z,"//",y, "=", hasil)

hasil1 = x + y * z
print(x,'+',y,'*',z,'=', hasil1)
# Kurung akan mengambil langkah paling pertama
hasil1 = (x + y) * z
print('(',x, '+', y,')', '*', z,'=', hasil1)