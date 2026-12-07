#   CASTING TIPE DATA
#       --->> Merubah dari satu tipe data ke tipe lain
#      Tipe data : int, str, bool, float

## INTEGER
print("=====INTEGER=====")

data_int        = 23
print("data :", data_int, "---> bertipe :", type(data_int))

data_float      =   float(data_int)
data_str        =   str(data_int)
data_bool       =   bool(data_int)  # AKAN FALSE JIKA NILAI = 0
print("data :", data_float, "---> bertipe :", type(data_float))
print("data :", data_str, "---> bertipe :", type(data_str))
print("data :", data_bool, "---> bertipe :", type(data_bool))

## FLOAT
print("=====FLOAT=====")

data_float = 8.9
print("data :", data_float, "---> bertipe :", type(data_float))

data_int        =   int(data_float) # AKAN DIBULATKAN KEBAWAH
data_str        =   str(data_float)
data_bool       =   bool(data_float) # AKAN FALSE JIKA NILAI = 0
print("data :", data_int, "---> bertipe :", type(data_int))
print("data :", data_str, "---> bertipe :", type(data_str))
print("data :", data_bool, "---> bertipe :", type(data_bool))

## BOOLEAN
print("=====BOOLEAN=====")

data_bool = True
print("data :", data_bool, "---> bertipe :", type(data_bool))

data_int        =   int(data_bool)
data_str        =   str(data_bool)
data_float       =   float(data_bool) 
print("data :", data_int, "---> bertipe :", type(data_int))
print("data :", data_str, "---> bertipe :", type(data_str))
print("data :", data_float, "---> bertipe :", type(data_float))

## STRING
print("=====STRING=====")

data_str = "0"
print("data :", data_str, "---> bertipe :", type(data_str))

data_int        =   int(data_str) # STRING HARUS ANGKA
data_bool        =   bool(data_str) # AKAN FALSE JIKA STRING KOSONG
data_float       =   float(data_str) # STRING HARUS ANGKA
print("data :", data_int, "---> bertipe :", type(data_int))
print("data :", data_bool, "---> bertipe :", type(data_bool))
print("data :", data_float, "---> bertipe :", type(data_float))
