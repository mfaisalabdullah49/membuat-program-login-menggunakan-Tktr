# silakan lakukan latihan nilai faktorial dari inputan yang di lakukan memalui Keyboard
# 4! = 4x3x2x1


# angka = int(input("masukan angka faktorial : "))
# hasil = 1
# for i in range(1,angka,+1):
#     hasil =hasil*i
# print("hasil  {}! adalah {}".format(angka, hasil))

# silahkan buat program untuk penjumlahan sum dari angka mulai 1
# samapi dengan maksimal dimasukan melalui input keyborad

angka = int(input("masukan angka penjumlhan :"))
sum = 0
for i in range(1,angka+1):
    sum =sum+i
print("hasil  sum dari 1 sampai{} adalah {}".format(angka,sum))
