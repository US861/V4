import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from product_view import ProductsView
from order_view import OrdersView

class MainWindow:
    # Главное окно после авторизации
    def __init__(self, root, user):
        self.root = root
        self.user = user
        self.root.title("Магазин игрушек")
        self.root.geometry("1200x700")
        try:
            icon = ImageTk.PhotoImage(file="resources/icon.ico")
            self.root.iconphoto(True, icon)
        except:
            pass
        self.db = self._get_db()
        self.setup_ui()

    # Получение базы данных
    def _get_db(self):
        from db import Database
        return Database()

    # Запуск интерфейса
    def setup_ui(self):
        top_frame = tk.Frame(self.root, bg="#F5DEB3")
        top_frame.pack(side=tk.TOP, fill=tk.X)

        # Попытка отображения
        try:
            logo_img = Image.open("resources/icon.ico")
            logo_img = logo_img.resize((40, 40), Image.LANCZOS)
            logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(top_frame, image=logo_photo, bg="#F5DEB3")
            logo_label.image = logo_photo
            logo_label.pack(side=tk.LEFT, padx=10)
        except:
            pass

        if self.user:
            name = self.user['full_name']
            role = self.user['role']
            lbl = tk.Label(top_frame, text=f"{name} ({role})", font=("Arial", 12), bg="#F5DEB3")
        else:
            lbl = tk.Label(top_frame, text="Гость", font=("Arial", 12), bg="#F5DEB3")
        lbl.pack(side=tk.RIGHT, padx=10, pady=5)

        tk.Button(top_frame, text="Выйти", command=self.logout).pack(side=tk.RIGHT, padx=10)

        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        if self.user:
            role = self.user['role']
            # Проверяем роли
            if role in ('Администратор', 'Менеджер'):
                self.notebook = ttk.Notebook(self.main_frame)
                self.notebook.pack(fill=tk.BOTH, expand=True)

                self.products_view = ProductsView(self.notebook, self.user, self.db)
                self.notebook.add(self.products_view, text="Товары")

                self.orders_view = OrdersView(self.notebook, self.user, self.db)
                self.notebook.add(self.orders_view, text="Заказы")
            else:  # Авторизированный клиент
                self.products_view = ProductsView(self.main_frame, self.user, self.db)
                self.products_view.pack(fill=tk.BOTH, expand=True)
        else:  # гость
            self.products_view = ProductsView(self.main_frame, None, self.db)
            self.products_view.pack(fill=tk.BOTH, expand=True)

    # Разлогирование
    def logout(self):
        self.root.destroy()
        root = tk.Tk()
        from login import LoginWindow
        LoginWindow(root)
        root.mainloop()