# buatlah variable untuk menangi data 
# peserta kelas bahwa :
# -hari pertama mahaasiwa masuk adalah 
# Lukman, Andi, Soleha, dan Putri
# -hari kedua mahasiswa yang masuk adalah
# Soleha, Putr, dan Andi

# Soal :
# a. Masukan data hari pertama ke dalam tuple
# kemudian cetak

# b. masukan data hari kedua ke dalam set
# kemudian cetak

# c.cetak nama soleha dari tuple hari pertama
# d.gabungkan tuple hari pertama dengan set hari kedua kemudian cetak hasilnya
# e.cari ada berapa data putri dalam tuple gabungan
# f.adakah nama lukman dalam dalam hari kedua
# g.cari apakah ada nama andi dalam tuple gabungan
#kemudian cetak smua isi tuple gabungan mengguakan pengulangan

hari_pertama = ("Lukman", "Andi", "Soleha", "Putri")
print("Hari pertama mahasiswa masuk:", hari_pertama)
hari_kedua = {"Soleha", "Putri", "Andi"}
print("Hari kedua mahasiswa masuk:", hari_kedua)
print("Nama Soleha dari hari pertama:", hari_pertama[2])
gabungan = hari_pertama + tuple(hari_kedua)
print("Gabungan hari pertama dan kedua:", gabungan)
jumlah_putri = gabungan.count("Putri")
print("Jumlah data Putri dalam gabungan:", jumlah_putri)
nama_lukman_hari_kedua = "Lukman" in hari_kedua
print("Adakah nama Lukman dalam hari kedua?", nama_lukman_hari_kedua)
nama_andi_gabungan = "Andi" in gabungan
print("Adakah nama Andi dalam gabungan?", nama_andi_gabungan)
print("Isi gabungan hari pertama dan kedua:")
for nama in gabungan:
    print(nama)

