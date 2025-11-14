import tkinter as tk
from tkinter import messagebox
import json, hashlib, os

from chat_window import ChatWindow  
from aes_encryption import AESEncryption  
USER_FILE = "users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

class LoginWindow:
    def __init__(self, root, on_signup_callback, aes):
        self.root = root
        self.aes = aes      
        self.on_signup_callback = on_signup_callback

        tk.Label(root, text="Secure Messaging Login", font=("Arial", 14, "bold")).pack(pady=10)
        tk.Label(root, text="Username:").pack()
        self.username_entry = tk.Entry(root)
        self.username_entry.pack()

        tk.Label(root, text="Password:").pack()
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack()

        tk.Button(root, text="Login", command=self.login_user, bg="#4CAF50", fg="white").pack(pady=10)
        tk.Button(root, text="Sign Up", command=self.on_signup_callback).pack()

    def login_user(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Warning", "Please enter username and password!")
            return

        if not os.path.exists(USER_FILE):
            messagebox.showerror("Error", "No users found! Please sign up first.")
            return

        try:
            with open(USER_FILE, "r") as f:
                users = json.load(f)
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Users file is corrupted.")
            return

        entered_hash = hash_password(password)

        if username not in users or users[username] != entered_hash:
            messagebox.showerror("Error", "Invalid username or password!")
            return

        messagebox.showinfo("Success", f"Welcome, {username}!")

        ChatWindow(username, self.aes)
