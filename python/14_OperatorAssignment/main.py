# OPERASI YANG DAPAT DILAKUKAN DENGAN PENYINGKATAN
# OPERASI DITAMBAH DENGAN ASSIGNMENT

a = 5  # Ini adalah OPERATOR ASSIGNMENT
print("nilai a =", a)

a += 1 # Artinya a = a + 1
print("nilai a += 1, nilai a menjadi: ", a)

a -= 1 # Artinya a = a - 1
print("nilai a -= 1, nilai a menjadi: ", a)

a *= 4 # Artinya a = a * 4
print("nilai a *= 4, nilai a menjadi: ", a)

a /= 2 # Artinya a = a / 2
print("nilai a /= 2, nilai a menjadi: ", a)

# MODULUS DAN FLOOR DIVISION
b = 10
print("\nnilai b =", b)
b %= 3
print("nilai b %= 3, nilai b menjadi: ", b)

b = 10
print("\nnilai b =", b)
b //= 4
print("nilai b //= 4, nilai b menjadi: ", b)

# PANGKAT ATAU EKSPONEN
b = 2
print("\nnilai b =", b)
b **= 3
print("nilai b **= 3, nilai b menjadi: ", b)


## OPERASI BITWISE

# OR
c = True
print("\nnilai c =", c)
c |= False
print("nilai c |= False, nlai c menjadi: ", c)
c = True
print("nilai c =", c)
c |= True
print("nilai c |= True, nlai c menjadi: ", c)

# AND
c = True
print("\nnilai c =", c)
c &= False
print("nilai c &= False, nlai c menjadi: ", c)
c = True
print("nilai c =", c)
c &= True
print("nilai c &= True, nlai c menjadi: ", c)

# XOR
c = True
print("\nnilai c =", c)
c ^= False
print("nilai c ^= False, nlai c menjadi: ", c)
c = True
print("nilai c =", c)
c ^= True
print("nilai c ^= True, nlai c menjadi: ", c)

# Geser geser
d = 0b0100
print("\nnilai d =",  format(d,'04b'), "atau",d)
d >>= 2
print("nilai d >>= 2",  format(d,'04b'), "atau",d)
d <<= 1
print("nilai d <<= 1",  format(d,'04b'), "atau",d)

