# import tkinter as tk

# root = tk.Tk()

# # buat label dengan teks
# Hello_Label = tk.Label(root, text="Hello mahasiswa")

# # Tampilam labil di jendela
# Hello_Label.pack()


# # run
# root.mainloop()

# import tkinter as tk

# root = tk.Tk()

# logo = tk .PhotoImage(file="python gif 1.gif")

# # buat label dengan gambar di kanan
# Hello_Label = tk.Label(root, image=logo).pack(side="right")

# # label dengan tekx di kirir
# explanation ="Hello mahasiswa"
# dec_label = tk.Label(root,
#             justify=tk.LEFT,
#             padx=10,
#             text=explanation).pack(side="left")

# # run
# root.mainloop()



# import tkinter as tk

# # buat jendela utama 
# master = tk.Tk()

# # label input
# tk.Label(master, text="Nama").grid(row=0)
# tk.Label(master, text="Alamat").grid(row=1)

# # entry  untuk nama dan alamat 
# e1 = tk.Entry(master)
# e2 = tk.Entry(master)

# e1.grid(row=0, column=1)
# e2.grid(row=1, column=1)

# # run 
# tk.mainloop()



import tkinter as tk

# buat jendela utama
master = tk.Tk()
master.title("program biodata")

#label input
tk.Label(master, text="Nama").grid(row=0)
tk.Label(master, text="Alamat").grid(row=1)

#Entry untuk nama dan alamat
e1 = tk.Entry(master)
e2 = tk.Entry(master)

e1.grid(row=0, column=1)
e2.grid(row=1, column=1)



# fungsi untuk menampilkan data
def show_data():
    txt_nama = " Nama saya : %s"%(e1.get())
    txt_alamat = " Alamat saya : %s"%(e2.get())
    
    # tombol hasil
    tk.Label(master, text=txt_nama,).grid(row=4, columnspan=2)
    tk.Label(master, text=txt_alamat).grid(row=5, columnspan=2)
    
# tombol show
bt_show = tk.Button(master, text="show", command=show_data)
bt_show.grid(row=3, column=0, sticky=tk.W, pady=4)

tk.mainloop()






