def option():
    print("pilih lh sala satu dari ketiga fungsional berikut")
    print("1. Jam ke Menit")
    print("2. Jam ke Detik")
    print("3. Keluar dari program")
    pilihan = int(input("Masukkan pilihan anda: "))
    return pilihan


def jam_ke_menit(jam):
    menit = jam * 60
    return menit


def jam_ke_detik(jam):
    detik = jam * 3600
    return detik


pilihan = 0
while pilihan != 3:
    pilihan = option()

    if pilihan == 3:
        print("Program selesai. Terima kasih!")
        break

    elif pilihan == 1 or pilihan == 2:
        jam = int(input("Masukkan jumlah jam: "))

        if pilihan == 1:
            menit = jam_ke_menit(jam)
            print("Hasil konversi: {}".format(menit))
        else:
            detik = jam_ke_detik(jam)
            print("Hasil konversi: {}".format(detik))

    else:
        print("Pilihan tidak valid! Silakan pilih 1, 2, atau 3.")