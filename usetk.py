import tkinter as tk
from tkinter import messagebox


root = tk.Tk()

root.title("Tkinter Demo App")
root.geometry("350x200")

def show_message():
    messagebox.showinfo("Hello","Welcome to"
    "your first Tkinter app.")
label = tk.Label(root, text = "My First App!",
font=("Arial", 14))
label.pack(pady=40)

button = tk.Button(root, text="Click Me!",
command = show_message)
button.pack()

root.mainloop()