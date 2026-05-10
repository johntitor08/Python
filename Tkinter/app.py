import tkinter as tk
from tkinter import messagebox

def on_button_click():
    messagebox.showinfo("Information", "Button clicked!")

root = tk.Tk()
root.title("Simple GUI")
root.geometry("300x200")
label = tk.Label(root, text="Hello World!")
label.pack(pady=10)
button = tk.Button(root, text="Click Me", command=lambda: on_button_click())
button.pack(pady=20)
text = tk.Text(root, height=5, width=30)
text.pack(pady=10)
root.mainloop()
