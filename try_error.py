# 10 * (1/0)

# zero division error
try:
    10 * (1/0)
except ZeroDivisionError:
    print("Error: Pembagian dengan nol tidak diperbolehkan.")
    

file = open('non_existent_file.txt', 'r')


try:
    file = open('non_existent_file.txt', 'r')
except FileNotFoundError:
    print("Error: File tidak ditemukan.")

umur = int(input("Masukkan umur Anda: "))

while True: 
    try:
        umur = int(input("Masukkan umur Anda: "))
        break
    except ValueError:
        print("Error: Input harus berupa angka ")
    else:
        print(f"Umur Anda adalah {umur} tahun.")
try:
    dictonary = {"satu": 1, "dua":2}
    print(dictonary["satu"])
except KeyError:
    print("Error: Kunci tidak ditemukan dalam kamus.")


try:
    data =[10, 20, 30]
    idx = int(input("Masukan index (0-2): "))
    print(f"Data pada index {idx} adalah {data[idx]}")
except IndexError:
    print("Error: Index tidak tersedia.")
except ValueError:
    print("Error: Input harus berupa angka.")
else:
    print("Program selesai tanpa error.")

raise
try:
    a = 10 * "lima"
    raise NameError("Error type")
except NameError:
    print("Tipe data error")
    raise
except TypeError:
    print("Tipe data tidak sesuai")
    raise

try:
    data1 = int(input("Masukan angka pertama: "))
    data2 = int(input("Masukan angka kedua: "))
    hasil =  data1 / data2
    print(f"hasil pembagian data adalah: {data1} / {data2} = {hasil} ")
    
except ZeroDivisionError:
    print(" Error : pembagian dengan nol tidak diperbolehkan ")
except ValueError:
    print(" Error : Input harus berupa angka ")
    
    
    

