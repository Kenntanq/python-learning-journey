# OPERASI LOGIKA ATAU BOOLEAN

# NOT, OR, AND, XOR

# NOT
print("===== NOT =====")
a = True
c = not a

print('data a:', a)
print('----------------NOT')
print('data c:', c)

# OR ----> Jika salah satu TRUE maka hasilnya adalah TRUE (sama kayak pertambahan)
print("===== OR =====") 
a = False
b = False
c = a or b
print(a,'OR',b,'=',c)
a = True
b = False
c = a or b
print(a,' OR',b,'=',c)
a = False
b = True
c = a or b
print(a,'OR',b,' =',c)
a = True
b = True
c = a or b
print(a,' OR',b,' =',c) 

# AND ----> Hanya akan TRUE jika KEDUANYA TRUE (sama kayak perkalian)
print("===== AND =====") 
a = False
b = False
c = a and b
print(a,'AND',b,'=',c)
a = True
b = False
c = a and b
print(a,' AND',b,'=',c)
a = False
b = True
c = a and b
print(a,'AND',b,' =',c)
a = True
b = True
c = a and b
print(a,' AND',b,' =',c) 

# XOR ----> Akan TRUE jika SALAH SATU TRUE, sisanya FALSE
print("===== XOR =====") 
a = False
b = False
c = a ^ b
print(a,'XOR',b,'=',c)
a = True
b = False
c = a ^ b
print(a,' XOR',b,'=',c)
a = False
b = True
c = a ^ b
print(a,'XOR',b,' =',c)
a = True
b = True
c = a ^ b
print(a,' XOR',b,' =',c) 
