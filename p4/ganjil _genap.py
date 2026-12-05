# ganjil_genap.py
# tugas 1: menentukan bilangan ganjil dan genap 

# input
angka = int(input("angka:"))

# proses dan output 
# sisa bagi 2 bernilai 0 berarti genap
if angka % 2==0:
  print(f"{angka} adalah bilangan genap")
else:
  print(f"{angka} adalah bilangan ganjil")
  
