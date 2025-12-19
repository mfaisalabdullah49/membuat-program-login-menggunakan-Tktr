a = range(1,8,+3) # melakukan incement dengan penambahan 3
print("berikut isi variabel a : {}".format(list(a)))

b = range(10,2,-2) # melakukan decrement dengan pengurangan 2
print("berikut isi variabel b : {}".format(list(b)))

for i in range(10,2,-2):
    print("isi i adalah {}".format(i))

for i,item in enumerate(range(10,2,-2)):
    print("isi i pada index {} adalah {}".format(i, item)) 