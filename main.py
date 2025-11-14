import tkinter as tk
from login_window import LoginWindow
from signup_window import SignUpWindow
from aes_encryption import AESEncryption

class SecureMessagingUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Secure Messaging App")
        self.root.geometry("400x300")
        self.current_window = None
        self.aes = AESEncryption()
        self.show_login()

    def show_login(self):
        if self.current_window:
            self.current_window.destroy()
        self.current_window = tk.Frame(self.root)
        self.current_window.pack(fill="both", expand=True)
        LoginWindow(self.current_window, on_signup_callback=self.show_signup, aes=self.aes)

    def show_signup(self):
        if self.current_window:
            self.current_window.destroy()
        self.current_window = tk.Frame(self.root)
        self.current_window.pack(fill="both", expand=True)
        SignUpWindow(self.current_window, on_back_callback=self.show_login)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SecureMessagingUI()
    app.run()
