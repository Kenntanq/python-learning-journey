## OPERASI BITWISE, OPERASI BINER, BINARY

a = 10
b = 6

#  Bitwise OR ( | ) ----> akan true apabila salah satu bernilai true ataupun keduanya true
c = a | b
print("==========OR==========")
print("Nilai :", a, ", Biner :", format(a, "08b"))
print("Nilai :", b, ", Biner  :", format(b, "08b"))
print("-------------------------------------- ( | )")
print("Nilai :", c, ", Biner :", format(c, "08b"))

# Bitwise AND ( & ) ----> hanya akan true apabila semuanya true
c = a & b
print("==========AND==========")
print("Nilai :", a, ", Biner :", format(a, "08b"))
print("Nilai :", b, ", Biner  :", format(b, "08b"))
print("-------------------------------------- ( & )")
print("Nilai :", c, ", Biner  :", format(c, "08b"))

# Bitwise XOR ( ^ ) ----> kalau keduanya sama maka akan false, sedangkan jika salah satu true maka hasilnya true
c = a ^ b
print("==========XOR==========")
print("Nilai :", a, ", Biner :", format(a, "08b"))
print("Nilai :", b, ", Biner  :", format(b, "08b"))
print("-------------------------------------- ( ^ )")
print("Nilai :", c, ", Biner :", format(c, "08b"))

# Bitwise NOT ( ~ ) ----> mirrornya dimulai dari -1 dan 0
c = ~a
print("==========NOT==========")
print("Nilai :", a, ", Biner :", format(a, "08b"))
print("-------------------------------------- ( ~ )")
print("Nilai :", c, ", Biner :", format(c, "08b"))
print("-------------------------------------- ( ^ )") # ---> kalau mau kebalikannya bisa gunakan XOR seperti ini
d = 0b0000001001
e = 0b1111111111 # ---> pakai ini untuk XOR
print("Nilai :", d^e, ", Biner :", format(d^e, "08b"))

## SHIFTING

# Shift Right
print("==========>>==========")
c = a >> 3 # --> geser ke kanan sebanyak 3
print("Nilai :", a, ", Biner :", format(a, "08b"))
print("-------------------------------------- ( >> )")
print("Nilai :", c, ", Biner :", format(c, "08b"))

# Shift Left
print("==========<<==========")
c = a << 3 # --> geser ke kiri sebanyak 3
print("Nilai :", a, ", Biner :", format(a, "08b"))
print("-------------------------------------- ( << )")
print("Nilai :", c, ", Biner :", format(c, "08b"))


