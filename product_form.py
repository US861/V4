import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import os
import shutil
import random
import string

class ProductForm(tk.Toplevel):
    def __init__(self, parent, db, mode='add', article=None):
        super().__init__(parent)
        self.parent = parent
        self.db = db
        self.mode = mode
        self.article = article
        self.photo_path = None
        self.photo_image = None
        self.title("Товар" if mode == 'add' else "Редактирование товара")
        self.geometry("600x700")
        self.resizable(False, False)
        self.setup_ui()
        if mode == 'edit' and article:
            self.load_data()

    # Прогрузка интерфейса
    def setup_ui(self):
        main_frame = tk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        photo_frame = tk.Frame(main_frame)
        photo_frame.pack(fill=tk.X, pady=5)
        tk.Label(photo_frame, text="Фото:").pack(side=tk.LEFT)
        self.photo_label = tk.Label(photo_frame, width=100, height=80, relief=tk.SUNKEN)
        self.photo_label.pack(side=tk.LEFT, padx=5)
        try:
            img = Image.open("resources/picture.png").resize((100, 80), Image.LANCZOS)
            self.photo_image = ImageTk.PhotoImage(img)
            self.photo_label.config(image=self.photo_image)
        except:
            pass
        tk.Button(photo_frame, text="Загрузить", command=self.load_photo).pack(side=tk.LEFT, padx=5)

        fields = [
            ("Наименование:", "name"),
            ("Категория:", "category"),
            ("Производитель:", "manufacturer"),
            ("Поставщик:", "supplier"),
            ("Цена:", "price"),
            ("Единица измерения:", "unit"),
            ("Количество на складе:", "stock"),
            ("Скидка (%):", "discount")
        ]
        self.entries = {}
        for label, key in fields:
            frame = tk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=2)
            tk.Label(frame, text=label, width=20, anchor='e').pack(side=tk.LEFT)
            if key in ('category', 'supplier'):
                values = self.db.fetch_all(f"SELECT DISTINCT {key} FROM products WHERE {key} IS NOT NULL")
                value_list = [v[key] for v in values]
                var = tk.StringVar()
                combo = ttk.Combobox(frame, textvariable=var, values=value_list, state='normal')
                combo.pack(side=tk.LEFT, fill=tk.X, expand=True)
                self.entries[key] = var
            else:
                entry = tk.Entry(frame)
                entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
                self.entries[key] = entry

        frame = tk.Frame(main_frame)
        frame.pack(fill=tk.X, pady=2)
        tk.Label(frame, text="Описание:", width=20, anchor='e').pack(side=tk.LEFT)
        self.desc_text = tk.Text(frame, height=5, width=40)
        self.desc_text.pack(side=tk.LEFT, fill=tk.X, expand=True)

        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Сохранить", command=self.save).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Отмена", command=self.destroy).pack(side=tk.LEFT, padx=5)

    # Загрузка фото
    def load_photo(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png")])
        if file_path:
            dest_dir = "resources/images"
            os.makedirs(dest_dir, exist_ok=True)
            ext = os.path.splitext(file_path)[1]
            new_name = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10)) + ext
            dest_path = os.path.join(dest_dir, new_name)
            shutil.copy2(file_path, dest_path)
            self.photo_path = dest_path
            try:
                img = Image.open(dest_path).resize((100, 80), Image.LANCZOS)
                self.photo_image = ImageTk.PhotoImage(img)
                self.photo_label.config(image=self.photo_image)
            except:
                pass

    # Загрузка данных
    def load_data(self):
        product = self.db.fetch_one("SELECT * FROM products WHERE article = %s", (self.article,))
        if not product:
            messagebox.showerror("Ошибка", "Товар не найден")
            self.destroy()
            return
        self.entries['name'].insert(0, product['name'])
        self.entries['category'].set(product['category'] or '')
        self.entries['manufacturer'].insert(0, product['manufacturer'] or '')
        self.entries['supplier'].set(product['supplier'] or '')
        self.entries['price'].insert(0, str(product['price']))
        self.entries['unit'].insert(0, product['unit'] or '')
        self.entries['stock'].insert(0, str(product['stock']))
        self.entries['discount'].insert(0, str(product['discount'] or 0))
        self.desc_text.insert('1.0', product['description'] or '')
        if product['photo_path'] and os.path.exists(product['photo_path']):
            self.photo_path = product['photo_path']
            try:
                img = Image.open(self.photo_path).resize((100, 80), Image.LANCZOS)
                self.photo_image = ImageTk.PhotoImage(img)
                self.photo_label.config(image=self.photo_image)
            except:
                pass

    # Сохранение товара
    def save(self):
        try:
            name = self.entries['name'].get().strip()
            if not name:
                messagebox.showerror("Ошибка", "Наименование обязательно")
                return
            category = self.entries['category'].get().strip()
            manufacturer = self.entries['manufacturer'].get().strip()
            supplier = self.entries['supplier'].get().strip()
            price_str = self.entries['price'].get().strip()
            if not price_str:
                messagebox.showerror("Ошибка", "Введите цену")
                return
            price = float(price_str)
            if price < 0:
                messagebox.showerror("Ошибка", "Цена не может быть отрицательной")
                return
            unit = self.entries['unit'].get().strip()
            stock_str = self.entries['stock'].get().strip()
            if not stock_str:
                messagebox.showerror("Ошибка", "Введите количество")
                return
            stock = int(stock_str)
            if stock < 0:
                messagebox.showerror("Ошибка", "Количество не может быть отрицательным")
                return
            discount_str = self.entries['discount'].get().strip()
            discount = int(discount_str) if discount_str else 0
            if discount < 0 or discount > 100:
                messagebox.showerror("Ошибка", "Скидка должна быть от 0 до 100")
                return
            description = self.desc_text.get('1.0', tk.END).strip()
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте правильность числовых полей")
            return

        photo_path = self.photo_path if self.photo_path else None

        if self.mode == 'add':
            article = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
            existing = self.db.fetch_one("SELECT article FROM products WHERE article = %s", (article,))
            while existing:
                article = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
                existing = self.db.fetch_one("SELECT article FROM products WHERE article = %s", (article,))
            query = """INSERT INTO products (article, name, unit, price, supplier, manufacturer, category, discount, stock, description, photo_path)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            self.db.execute_query(query, (article, name, unit, price, supplier, manufacturer, category, discount, stock, description, photo_path))
            messagebox.showinfo("Успех", "Товар добавлен")
        else:
            query = """UPDATE products SET name=%s, unit=%s, price=%s, supplier=%s, manufacturer=%s, category=%s, discount=%s, stock=%s, description=%s, photo_path=%s
                       WHERE article=%s"""
            self.db.execute_query(query, (name, unit, price, supplier, manufacturer, category, discount, stock, description, photo_path, self.article))
            if photo_path and self.article:
                old = self.db.fetch_one("SELECT photo_path FROM products WHERE article = %s", (self.article,))
                if old and old['photo_path'] and old['photo_path'] != photo_path and os.path.exists(old['photo_path']):
                    os.remove(old['photo_path'])
            messagebox.showinfo("Успех", "Товар обновлён")
        self.destroy()