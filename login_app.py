import tkinter as tk
from tkinter import messagebox

# Function to clear input fields
def clear_fields():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    message_label.config(text="")

# Function to handle login validation
def login():
    username = username_entry.get()
    password = password_entry.get()

    if not username or not password:
        message_label.config(text="⚠ Please enter both Username and Password", fg="red")
    elif username == "admin" and password == "1234":  # Example credentials
        message_label.config(text="")
        show_welcome(username)
    else:
        message_label.config(text="❌ Invalid Username or Password", fg="red")

# Function to show welcome message on successful login
def show_welcome(user):
    login_frame.pack_forget()  # Hide login frame
    welcome_label.config(text=f"Welcome, {user}!", fg="green", font=("Arial", 16))
    welcome_frame.pack(pady=50)

# Main Window
root = tk.Tk()
root.title("User Login")
root.geometry("350x300")
root.resizable(False, False)

# Optional: Set window icon (replace 'icon.ico' with your icon path)
# root.iconbitmap("icon.ico")

# Frame for login form
login_frame = tk.Frame(root)
login_frame.pack(pady=30)

# Username Label and Entry
username_label = tk.Label(login_frame, text="Username:", font=("Arial", 12))
username_label.pack(anchor="w", pady=(0,5))
username_entry = tk.Entry(login_frame, font=("Arial", 12))
username_entry.pack(fill="x", pady=(0,10))

# Password Label and Entry
password_label = tk.Label(login_frame, text="Password:", font=("Arial", 12))
password_label.pack(anchor="w", pady=(0,5))
password_entry = tk.Entry(login_frame, font=("Arial", 12), show="*")
password_entry.pack(fill="x", pady=(0,10))

# Message Label for validation
message_label = tk.Label(login_frame, text="", font=("Arial", 10))
message_label.pack()

# Buttons Frame
button_frame = tk.Frame(login_frame)
button_frame.pack(pady=10)

login_button = tk.Button(button_frame, text="Login", width=10, command=login)
login_button.pack(side="left", padx=5)

clear_button = tk.Button(button_frame, text="Clear", width=10, command=clear_fields)
clear_button.pack(side="left", padx=5)

# Welcome Frame
welcome_frame = tk.Frame(root)
welcome_label = tk.Label(welcome_frame, text="", font=("Arial", 16))
welcome_label.pack()

# Run the application
root.mainloop()
