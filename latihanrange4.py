# silahkan buat program untuk mencari angka maksimal
# yang di masukan memalui 2 input keyboard

angka1 = input("masukkan angka pertama :")
angka2 = input("masukan angka kedua :")
temp_maks=0
if angka1>angka2:
    temp_maks=angka2
else:
    temp_maks=angka1
    
    print("angka maksimal adalah {}".format(temp_maks))