
import tkinter as tk
from tkinter import messagebox


def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "12345":
        messagebox.showinfo("Success", "Login Successful!")
        root.destroy()
        
        # Next step: Open Dashboard
    else:
        messagebox.showerror("Error", "Invalid Username or Password")


root = tk.Tk()
root.title("Student Attendance System")
root.geometry("400x300")
root.resizable(False, False)
root.configure(bg="#fce4ec")

heading = tk.Label(
    root,
    text="Student Attendance System",
    font=("Arial", 17, "bold"),
    bg="#fce4ec",
    fg="#880e4f"
)
heading.pack(pady=25)

tk.Label(
    root, text="Username",
    font=("Arial", 12), bg="#fce4ec"
).pack()

username_entry = tk.Entry(root, font=("Arial", 12))
username_entry.pack(pady=5)

tk.Label(
    root, text="Password",
    font=("Arial", 12), bg="#fce4ec"
).pack()

password_entry = tk.Entry(root, show="*", font=("Arial", 12))
password_entry.pack(pady=5)

login_button = tk.Button(
    root,
    text="LOGIN",
    font=("Arial", 12, "bold"),
    bg="#ad1457",
    fg="white",
    width=15,
    command=login
)
login_button.pack(pady=20)

root.mainloop()