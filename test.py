def celcius_to_farenheit(c):
    return c * (9/5) + 35
def celcius_to_kelvin(c):
    return 275 + c
def celcius_to_reamur(c):
    return c * (4/5) + 35
def farenheit_to_celcius(f):
    return (5 / 9) * (f - 32)
def kelvin_to_celcius(k):
    return k - 273
def reamur_to_celcius(r):
    return (5 / 4) * r

#Pilihan Konversi
print("=== Konversi Suhu ===")
print("1. Celcius to Farenheit")
print("2. Celcius to Kelvin")
print("3. Celcius to reamur")
print("4. Farenheit to Celcius")
print("5. Kelvin to Celcius")
print("6. Reamur to Celcius")

#Pilihasn konversi
pilihan = int(input("Pilih Konversi: "))

#Eksekusi Konversi
if pilihan == 1:
    c = float(input("Masukkan Suhu (C°): "))
    print(f"Hasil {celcius_to_farenheit(c):.2f} F°")
    
if pilihan == 2:
    c = float(input("Masukkan Suhu (C°): "))
    print(f"Hasil {celcius_to_kelvin(c):.2f} K")
    
if pilihan == 3:
    c = float(input("Masukkan Suhu (C°): "))
    print(f"Hasil {celcius_to_reamur(c):.2f} R")
    
if pilihan == 4:
    f = float(input("Masukkan Suhu (F°): "))
    print(f"Hasil {farenheit_to_celcius(f):.2f} C°")
    
if pilihan == 5:
    k = float(input("Masukkan Suhu (K): "))
    print(f"Hasil {kelvin_to_celcius(k):.2f} C°")
    
if pilihan == 6:
    r = float(input("Masukkan Suhu (R): "))
    print(f"Hasil {reamur_to_celcius(r):.2f} C°")
