# a = 10 --> a adalah variabel dengan nilai 10

# TIPE DATA : Angka Satuan yang tidak mengandung koma (Integer) 
Data_integer= 2
print("Data :", Data_integer)
print("-->Bertipe :", type(Data_integer))

# TIPE DATA : Angka dengan Koma (Float)
Data_float= 2.5
print("Data :", Data_float)
print("-->Bertipe :", type (Data_float))

# TIPE DATA : Angka dengan Koma (Float) 
Data_string = "Asep"
print("Data :", Data_string)
print("-->Bertipe :", type(Data_string))

# TIPE DATA : Biner True/False (Boolean)
Data_bool = True
print("Data :", Data_bool)
print("-->Bertipe :", type(Data_bool))

## TIPE DATA KHUSUS 

# Bilangan Kompleks
Data_complex = complex(5,6)
print("Data :", Data_complex)
print("-->Bertipe :", type(Data_complex))

# Tipe Data dari Bahasa C
from ctypes import c_double, c_long, c_char
Data_c_double = c_double(10.9)
print("Data :", Data_c_double)
print("-->Bertipe :", type(Data_c_double))