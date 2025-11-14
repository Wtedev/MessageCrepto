import tkinter as tk
from tkinter import scrolledtext, messagebox
import json
import os
from aes_encryption import AESEncryption

MESSAGES_FILE = "messages.json"
USER_FILE = "users.json"

class ChatWindow:
    def __init__(self, username, aes_cipher):
        self.username = username
        self.aes = aes_cipher
        self.other_users = self.load_other_users()
        self.receiver_var = tk.StringVar()

        if self.other_users:
            self.receiver_var.set(self.other_users[0])
        else:
            self.receiver_var.set("")

        if not os.path.exists(MESSAGES_FILE):
            with open(MESSAGES_FILE, "w") as f:
                json.dump({}, f)

        self.messages = self.load_messages()

        self.root = tk.Tk()
        self.root.title(f"Secure Chat - {self.username}")
        self.root.geometry("600x450")
        self.root.config(bg="#f2f2f2")

        tk.Label(
            self.root,
            text=f"Logged in as: {self.username}",
            font=("Arial", 12, "bold"),
            bg="#f2f2f2"
        ).pack(pady=5)

        top_frame = tk.Frame(self.root, bg="#f2f2f2")
        top_frame.pack(pady=5)

        tk.Label(
            top_frame,
            text="Chat with:",
            bg="#f2f2f2",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=5)

        if self.other_users:
            self.receiver_menu = tk.OptionMenu(
                top_frame,
                self.receiver_var,
                *self.other_users,
                command=lambda _: self.refresh_messages()
            )
            self.receiver_menu.pack(side="left", padx=5)
        else:
            tk.Label(
                top_frame,
                text="No other users yet.",
                bg="#f2f2f2",
                fg="red"
            ).pack(side="left", padx=5)

        self.chat_box = scrolledtext.ScrolledText(self.root, width=70, height=15, state="disabled")
        self.chat_box.pack(pady=10)

        bottom_frame = tk.Frame(self.root, bg="#f2f2f2")
        bottom_frame.pack(fill="x", pady=5)

        self.message_entry = tk.Entry(bottom_frame, width=40)
        self.message_entry.pack(side="left", padx=10)

        tk.Button(
            bottom_frame,
            text="Send",
            bg="#4CAF50",
            fg="white",
            command=self.send_message
        ).pack(side="left", padx=5)

        tk.Button(
            bottom_frame,
            text="Refresh",
            bg="#2196F3",
            fg="white",
            command=self.refresh_messages
        ).pack(side="left", padx=5)

        self.display_messages()
        self.root.mainloop()

    def load_other_users(self):
        if not os.path.exists(USER_FILE):
            return []
        try:
            with open(USER_FILE, "r") as f:
                users = json.load(f)
        except json.JSONDecodeError:
            users = {}
        return [u for u in users.keys() if u != self.username]

    def _chat_key(self):
        receiver = self.receiver_var.get()
        if not receiver:
            return None
        users = sorted([self.username, receiver])
        return f"{users[0]}_{users[1]}"

    def load_messages(self):
        chat_key = self._chat_key()
        if chat_key is None:
            return []
        try:
            with open(MESSAGES_FILE, "r") as f:
                all_messages = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            all_messages = {}
        return all_messages.get(chat_key, [])

    def save_messages(self):
        chat_key = self._chat_key()
        if chat_key is None:
            return
        try:
            with open(MESSAGES_FILE, "r") as f:
                all_messages = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            all_messages = {}
        all_messages[chat_key] = self.messages
        with open(MESSAGES_FILE, "w") as f:
            json.dump(all_messages, f)

    def display_messages(self):
        self.chat_box.config(state="normal")
        self.chat_box.delete(1.0, tk.END)
        self.chat_box.tag_config("me", foreground="#4CAF50")
        self.chat_box.tag_config("other", foreground="#3F51B5")
        if not self.receiver_var.get():
            self.chat_box.insert(tk.END, "No other users to chat with yet.\n")
            self.chat_box.config(state="disabled")
            return
        for msg in self.messages:
            sender = msg["sender"]
            try:
                decrypted = self.aes.decrypt(msg["text"])
                tag = "me" if sender == self.username else "other"
                self.chat_box.insert(tk.END, f"{sender}: {decrypted}\n", tag)
            except Exception:
                self.chat_box.insert(tk.END, f"{sender}: [Error decrypting message]\n")
        self.chat_box.config(state="disabled")

    def send_message(self):
        if not self.receiver_var.get():
            messagebox.showwarning("Warning", "No receiver selected!")
            return
        message = self.message_entry.get().strip()
        if not message:
            messagebox.showwarning("Warning", "Message cannot be empty!")
            return
        encrypted = self.aes.encrypt(message)
        self.messages.append({"sender": self.username, "text": encrypted})
        self.save_messages()
        self.display_messages()
        self.message_entry.delete(0, tk.END)

    def refresh_messages(self):
        self.messages = self.load_messages()
        self.display_messages()
