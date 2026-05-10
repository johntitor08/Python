import secrets
import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_strong_password(length):
    if length < 4:
        messagebox.showerror("Hata", "Şifre en az 4 karakter olmalı")
        return ""

    lower = secrets.choice(string.ascii_lowercase)
    upper = secrets.choice(string.ascii_uppercase)
    digit = secrets.choice(string.digits)
    symbol = secrets.choice(string.punctuation)

    remaining_length = length - 4
    all_chars = string.ascii_letters + string.digits + string.punctuation
    remaining = [secrets.choice(all_chars) for _ in range(remaining_length)]

    password_list = [lower, upper, digit, symbol] + remaining
    random.shuffle(password_list)
    return ''.join(password_list)

def generate():
    try:
        length = int(entry_length.get())
        password = generate_strong_password(length)
        entry_password.delete(0, tk.END)
        entry_password.insert(0, password)
    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin!")

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(entry_password.get())
    messagebox.showinfo("Kopyalandı", "Şifre panoya kopyalandı!")

# Tkinter GUI
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x200")

tk.Label(root, text="Şifre Uzunluğu:").pack(pady=5)
entry_length = tk.Entry(root)
entry_length.pack(pady=5)
entry_length.insert(0, "12")  # Varsayılan uzunluk

tk.Button(root, text="Şifre Oluştur", command=generate).pack(pady=10)

tk.Label(root, text="Oluşturulan Şifre:").pack(pady=5)
entry_password = tk.Entry(root, width=30)
entry_password.pack(pady=5)

tk.Button(root, text="Panoya Kopyala", command=copy_to_clipboard).pack(pady=10)

root.mainloop()
