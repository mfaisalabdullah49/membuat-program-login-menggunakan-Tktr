
import tkinter as tk

# buat jendela utama
master = tk.Tk()
master.title(" program  persegi panjang")

# buat label
tk.Label(master, text="masukan panjang").grid(row=0)
tk.Label(master, text="masukan lebar").grid(row=1)

# buat entry
e1 = tk.Entry(master)
e2 = tk.Entry(master)

e1.grid(row=0, column=1)
e2.grid(row=1, column=1)


# buat tombol dan buat hasilnya ada tempatnya
def hitung():

    panjang = float(e1.get()) 
    lebar = float(e2.get())
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    tk.Label(master, text="luas persegi panjang %.2f"% luas).grid(row=4, columnspan=2)
    tk.Label(master, text = " keliling persegi panjang: %.2f"% keliling).grid(row=5, columnspan=2)

    


bt_hitung = tk.Button(master, text="hitung", command=hitung)
bt_hitung.grid(row=3, column=0, sticky=tk.W, pady=4)

# tampilkan jendela
master.mainloop()


