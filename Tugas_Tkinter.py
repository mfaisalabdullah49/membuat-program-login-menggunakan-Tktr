# Buatlah program untuk menangani login menggunakan 
# Tkinter didalamnya ada 
# 1. Penerapan exception handling apabila 
# a. Apabila username bukan teks maka ada info peringatan
# b. Apabila password bukan angka maka akan ada peringantan 
# 2. Pengecekan username dan password: 
#     a. Apabila login berhasil maka akan ada info 
#     b. Apabila login gagal maka akan ada info 
#     4. Upload kode yang ada menuju repository github 
#     5. Screenshot seluruh tahapan pada langkah nomor 4 dan
#     berikan keterangan
#     6. Screenshot kode nomor 1 dan 2 beserta hasil eksekusi 
#     7. Apabila ada error dan diperbaiki silahkan discreenshot 
#     kemudian dijelaskan error bagian apa, kenapa dan 
# diperbaiki bagaimana

import tkinter as tk
from tkinter import messagebox

def login():    
    try:
        username = username_entry.get()
        password = password_entry.get()
        if not username.isalpha():
            messagebox.showwarning("Peringatan", "Username harus berupa teks")
            return
        if not password.isdigit():
            messagebox.showwarning("Peringatan", "Password harus berupa angka")
            return
        if username == "paisal" and password == "12345":
            messagebox.showinfo("Login Berhasil", "Selamat datang, {}".format(username))
        else:
            messagebox.showerror("Login Gagal", "Username atau password salah")
    except Exception as e:
        messagebox.showerror("Error", "Terjadi kesalahan: {}".format(str(e)))

root = tk.Tk()
root.title("Program Login")

username_label = tk.Label(root, text="Username:")
username_label.pack()

username_entry = tk.Entry(root)
username_entry.pack()

password_label = tk.Label(root, text="Password:")
password_label.pack()

password_entry = tk.Entry(root, show="*")
password_entry.pack()

login_button = tk.Button(root, text="Login", command=login)
login_button.pack()

root.mainloop()

