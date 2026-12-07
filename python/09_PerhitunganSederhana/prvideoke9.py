## BUAT PROGRAM SATUAN KONVERSI DALAM FAHRENHEIT DAN KELVIN KE SATUAN LAIN

# Program Konversi Fahrenheit ke Satuan Lain
print("\nPROGRAM KONVERSI FAHRENHEIT KE SATUAN LAIN\n")
fahrenheit = float(input("Masukan suhu dalam Fahrenheit : "))
print("Suhu dalam Fahrenheit adalah :", fahrenheit, "F")

celcius = ( ( 5 / 9 ) * fahrenheit ) - 32
print("Suhu dalam Celcius adalah :", celcius, "C")
reamur = ( ( 4 / 9 ) * fahrenheit ) - 32
print("Suhu dalam Reamur adalah :", reamur, "R")
kelvin = ( ( 5 / 4 ) * fahrenheit ) + 241
print("Suhu dalam Kelvin adalah :", kelvin, "K")

# Program Konversi Kelvin ke Satuan Lain 
print("\nPROGRAM KONVERSI KELVIN KE SATUAN LAIN\n")
kelvin = float(input("Masukkan suhu dalam Kelvin : "))
print("Suhu dalam Kelvin adalah :", kelvin, "K")

celcius = kelvin - 273
print("Suhu dalam Celcius :", celcius, "C")
reamur = ( ( 4 / 5 ) * kelvin ) - 273
print("Suhu dalam Reamur :", reamur, "R")
fahrenheit = ((9/5)*(kelvin-273)+32)
print("Suhu dalam Fahrenheit :", fahrenheit, "R")





