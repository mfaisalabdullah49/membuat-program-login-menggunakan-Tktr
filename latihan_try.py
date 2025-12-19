try:
    nama_orang = []
    jumlah_nama = int(input("Masukkan jumlah nama yang akan diinput: "))
    for i in range(jumlah_nama):
        nama1 = str(input(f"Masukkan nama ke-{i + 1}: "))
        nama_orang.append(nama1)
except ValueError:
    print("Input harus berupa angka.")
    
index = int(input("Masukkan index nama yang ingin ditampilkan (0 hingga {}): ".format(jumlah_nama)))
try:
    print("Nama pada index {} adalah: {}".format(index, nama_orang[index]))
except IndexError:
    print(" Index tidak ada ")




