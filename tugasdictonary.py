#Dictonary
nama = {"Mady": 8, "Roger": 5, "Paul": 5, "Lucy": 7}

#Nomor 2
Nama_1 = {"ken": 8, "Andrea": 7, "Smith": 6}

# Nomor 3
nama.update(Nama_1)
print(nama)

# Nomor 4
nama["Roger"] = 8
nama["Paul"] = 8
nama["Smith"] = 8
print(nama)

# nomor 5
for nama, nilai in nama.items():
    if nilai >= 8 :
        print(nama, nilai)