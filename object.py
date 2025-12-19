# Profil Tweedledum (Immutable)
tweedledum_immutable = (
    "Tweedledum",  # Nama (str)
    "Gemuk, pendek",  # Penampilan (str)
    "Merah",  # Warna topi (str)
    1,  # Nomor identifikasi (int)
    ("Suka bertengkar", "Mengutip puisi"), # Ciri-ciri perilaku (tuple)
    True # Memiliki rattle baru (bool)
)

# Profil Tweedledee (Immutable)
tweedledee_immutable = (
    "Tweedledee",  # Nama (str)
    "Gemuk, pendek",  # Penampilan (str)
    "Merah",  # Warna topi (str)
    2,  # Nomor identifikasi (int)
    ("Suka bertengkar", "Mengutip puisi"), # Ciri-ciri perilaku (tuple)
    False # Telah merusak rattle (bool)
)
nama = "Faisal"  #imutable
print("Nama saya adalah : {}".format(nama))
nama = "Seouyon"
print("Nama saya adalah : {}".format(nama))

nama1 = (["banana" , "apple", "grape"])
print("Nama buah saya adalah : {}".format(nama1))

tupel_data = ("Faisal", 19, "Informatika", True) # bisa di masukan beragai macam type data
print("Nama : {}".format(tupel_data[2]))# untuk memnagil data di atas

#dictionary
data_diri = {
    "nama": "Faisal",
    "umur": 19,
    "prodi": "Informatika",
    "mahasiswa": True
}
#list
data_buah = ["banana", "apple", "grape"]
print("Nama buah saya adalah : {}".format(data_buah[1])) # untuk memnagil data di atas
data_buah[1] = "manggo" # merubah data di list
print("Nama buah saya adalah : {}".format(data_buah[1]))
data_buah.append("orange") # menambah data di list
print("Nama buah saya adalah : {}".format(data_buah))

#set
data_buah_set = {"banana", "apple", "grape"}
data_buah_set.add("manggo") # menambah data di set

#if else    
nilai = 85
if nilai >= 90:
    print("Nilai A")
elif nilai >= 80:
    print("Nilai B")
else:
    print("Nilai C")    
    
#while loop
count = 0
while count < 5:
    print("Count:", count)
    count += 1
#for loop
for buah in data_buah:
    print("Buah:", buah) 
    
#comlax
a = 2 + 3j
print("Bagian real:", a.real)
print("Bagian imajiner:", a.imag)

#dict
    

    
    
    
    
    
