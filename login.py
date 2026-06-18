import tkinter as tk
from tkinter import messagebox
from db import Database
from main_window import MainWindow

# Класс окна авторизации
class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Авторизация")
        self.root.geometry("400x300")
        self.db = Database()
        self.setup_ui()

    def setup_ui(self):
        tk.Label(self.root, text="Вход в систему", font=("Arial", 16)).pack(pady=10)
        tk.Label(self.root, text="Логин:").pack()
        self.login_entry = tk.Entry(self.root)
        self.login_entry.pack(pady=5)
        tk.Label(self.root, text="Пароль:").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=5)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Войти", command=self.login).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Войти как гость", command=self.guest_login).pack(side=tk.LEFT, padx=5)

    def login(self):
        login = self.login_entry.get()
        password = self.password_entry.get()
        user = self.db.fetch_one("SELECT * FROM users WHERE login = %s AND password = %s", (login, password))
        if user:
            self.root.destroy()
            root = tk.Tk()
            app = MainWindow(root, user)
            root.mainloop()
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль")

    def guest_login(self):
        self.root.destroy()
        root = tk.Tk()
        app = MainWindow(root, None)
        root.mainloop()