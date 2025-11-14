import tkinter as tk
from tkinter import messagebox
import json, os, hashlib

USER_FILE = "users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

class SignUpWindow:
    def __init__(self, parent_frame, on_back_callback):
        self.parent_frame = parent_frame
        self.on_back_callback = on_back_callback

        tk.Label(self.parent_frame, text="Create New Account", font=("Arial", 14, "bold")).pack(pady=10)
        tk.Label(self.parent_frame, text="Username:").pack()
        self.username_entry = tk.Entry(self.parent_frame)
        self.username_entry.pack()

        tk.Label(self.parent_frame, text="Password:").pack()
        self.password_entry = tk.Entry(self.parent_frame, show="*")
        self.password_entry.pack()

        tk.Button(self.parent_frame, text="Sign Up", command=self.register_user, bg="#4CAF50", fg="white").pack(pady=10)
        tk.Button(self.parent_frame, text="Back to Login", command=self.on_back_callback).pack()

    def register_user(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Warning", "All fields are required!")
            return

        users = {}
        if os.path.exists(USER_FILE):
            with open(USER_FILE, "r") as f:
                try:
                    users = json.load(f)
                except json.JSONDecodeError:
                    users = {}

        if username in users:
            messagebox.showerror("Error", "Username already exists!")
            return

        users[username] = hash_password(password)

        with open(USER_FILE, "w") as f:
            json.dump(users, f)

        messagebox.showinfo("Success", "Account created successfully!")
        self.on_back_callback()
