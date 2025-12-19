pilihan = 1
def option():   
    print("pilih salah satu dari ketiga fungsional berikut")
    print("1. luas persegi panjang")
    print("2. keliling persegi panjang")
    print("3. keluar dari program")
    pilihan = int(input("masukan pilihan anda:"))
    return pilihan

def luas_persegi_panjang (panjang, lebar):
    luas = panjang * lebar
    return luas

def keliling_persegi_panjang (panjang, lebar):
    keliling = 2 * (panjang + lebar)
    return keliling

while(pilihan<3):
    pilihan = option()
    if(pilihan == 3 or pilihan == 0):
        break
    else:
        panjang = int(input("masukan panjanag:"))
        lebar = int(input("masukan lebar:"))
        if pilihan == 1:
            luas = luas_persegi_panjang(panjang, lebar)
            print("luas persegi panjang adalah {}".format(luas))
        else:
            keliling = keliling_persegi_panjang(panjang, lebar)
            print("keliling persegi panjang adalah {}".format(keliling))
        
        