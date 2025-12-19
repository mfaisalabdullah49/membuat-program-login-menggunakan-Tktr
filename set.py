#frank sering membeli bebrapa keperluan rumah tangga di dupermaket
# hari pertama memebeli: keju , tepung , garam , gula coklat 
# hari kedua membeli : garam, gula, coklat, kecap

# soal set 
# a. buatlah 2 set untuk emnampun pembeli berdasarkan hari pertama dan kedua  # b. tambahakan "keju" pada pembelian hari kedua 
# c.  cari barang yang di beli di hari pertama dan pembelian hari kedua
# d. cari barang hari pertaman akan tetapi tidak di beli pada hari kedua
# e. hapus "garam" pada pembelian hari pertama 
# f. cari barang yag di beli di hari kedua akan tetapi tidak di beli pada hari pertama
# g. cari barang yang tidk sama pada pembelian hari pertama dan pembelian hari kedua 
# h. tampikan semua keperluan rumah tangga yang di beli pada hari pertama
# i. tampilkn semua keprluan rumah tangga yang di beli pada hari kedua

pembelian_hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
print("pembelian hari pertama:",pembelian_hari_pertama)
pembelian_hari_kedua = {"garam", "gula", "coklat","kecap"}
print("pembelian hari kedua:", pembelian_hari_kedua)
pembelian_hari_kedua.add("keju")
print("pembelian hari kedua:",pembelian_hari_kedua)
barang_beli_pertama_dan_kedua = pembelian_hari_pertama.intersection(pembelian_hari_kedua) 
hapus = pembelian_hari_pertama.remove("garam")
print("hapus garam pada pembelian pertama:",pembelian_hari_pertama)
difirence = pembelian_hari_kedua.difference(pembelian_hari_pertama)
print("barang kedua yang tidak dibeli hari pertama",difirence)
Tampilkan_Pembelian_pertama_dan_kedua = pembelian_hari_pertama.intersection(pembelian_hari_kedua)
print("keperluan rumah tangga yang di beli pada hari pertama dan kedua:", Tampilkan_Pembelian_pertama_dan_kedua)
tampilakn_Pembelian_hari_pertama = pembelian_hari_pertama
print("keperluan rumah tangga yang dibeli di hari pertama", tampilakn_Pembelian_hari_pertama)
a =1 
print(a)