# contoh fungsi tanpa parameter
def helo():
    print("hello world " )
    
    helo()
    
def sapa (nama):
        print("Halo", nama)
        
        sapa("Faisal")
        
def tambah(a, b):
    nilai = a + b
    print(" hasil dari penjumlahan adalah {}".format(nilai))
    
    tambah(2,3)
    
def welcome(name):
    return "Selamat Datang di dunia pemorgraman", name
    
print(welcome("Jakarta"))

def sapa (name):
    return "Halo", name

print(sapa("Faisal"))

def kali (x, y):
    return x * y, kali

hasil = kali(4,6)
print("hasil perkalian adalah {}".format(hasil))

phi = 3.14
def luas_lingkaran(r):
    luas = phi * r * r
    return luas
    

def keliling_lingkaran(r):
    keliling = phi * (2*r)
    return keliling

hitung_luas = luas_lingkaran(10)
print("luas lingkarn adalah: {}".format(hitung_luas))
hitung_keliling = keliling_lingkaran(50)
print("keliling lingkaran adalah: {}".format(hitung_keliling))

def volume_balok(panjang, lebar, tinggi):
    balok = panjang * lebar * tinggi
    return balok

hitung_balok = volume_balok(10,5,10)
print("hasil volume balok adalah: {}".format(hitung_balok))

def luas_permukaan_kubus(sisi):
    luas = 6 * sisi * sisi
    return luas

hitung_kubus = luas_permukaan_kubus(15)
print(" hasil permukaan kubus adalah : {}".format(hitung_kubus))

