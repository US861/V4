import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
from product_form import ProductForm

class ProductsView(tk.Frame):
    # Виджет для отображения списка товаров
    def __init__(self, parent, user, db):
        super().__init__(parent)
        self.user = user
        self.db = db
        self.photo_images = {}
        self.order_by = None
        self.is_admin = user and user['role'] == 'Администратор' if user else False
        self.has_filters = user and user['role'] in ('Администратор', 'Менеджер') if user else False
        self.setup_ui()
        self.load_products()

    # Запуск интерфейса
    def setup_ui(self):
        if self.has_filters:
            filter_frame = tk.Frame(self, bg="#F5DEB3")
            filter_frame.pack(fill=tk.X, padx=5, pady=5)

            tk.Label(filter_frame, text="Поиск:", bg="#F5DEB3").pack(side=tk.LEFT, padx=5)
            self.search_var = tk.StringVar()
            self.search_var.trace('w', lambda *args: self.load_products())
            search_entry = tk.Entry(filter_frame, textvariable=self.search_var, width=20)
            search_entry.pack(side=tk.LEFT, padx=5)

            tk.Label(filter_frame, text="Поставщик:", bg="#F5DEB3").pack(side=tk.LEFT, padx=5)
            self.supplier_var = tk.StringVar()
            self.supplier_var.trace('w', lambda *args: self.load_products())
            suppliers = self.db.fetch_all("SELECT DISTINCT supplier FROM products WHERE supplier IS NOT NULL")
            supplier_list = ["Все поставщики"] + [s['supplier'] for s in suppliers]
            self.supplier_combo = ttk.Combobox(filter_frame, textvariable=self.supplier_var,
                                               values=supplier_list, state="readonly", width=20)
            self.supplier_combo.set("Все поставщики")
            self.supplier_combo.pack(side=tk.LEFT, padx=5)

            if self.is_admin:
                tk.Button(filter_frame, text="Добавить товар", command=self.add_product,
                          bg="#DEB887").pack(side=tk.RIGHT, padx=5)
                tk.Button(filter_frame, text="Удалить товар", command=self.delete_product,
                          bg="#DEB887").pack(side=tk.RIGHT, padx=5)

        columns = ('article', 'name', 'category', 'description',
                   'manufacturer', 'supplier', 'price', 'unit', 'stock', 'discount', 'final_price')
        self.tree = ttk.Treeview(self, columns=columns, show='tree headings', height=20)

        style = ttk.Style()
        style.configure('Treeview', rowheight=70)

        self.tree.heading('#0', text='Фото')
        self.tree.column('#0', width=100, anchor='center', stretch=False)
        self.tree.heading('article', text='Артикул', command=lambda: self.sort_by('article'))
        self.tree.column('article', width=80, anchor='center')
        self.tree.heading('name', text='Наименование', command=lambda: self.sort_by('name'))
        self.tree.column('name', width=150)
        self.tree.heading('category', text='Категория', command=lambda: self.sort_by('category'))
        self.tree.column('category', width=120)
        self.tree.heading('description', text='Описание')
        self.tree.column('description', width=200)
        self.tree.heading('manufacturer', text='Производитель', command=lambda: self.sort_by('manufacturer'))
        self.tree.column('manufacturer', width=100)
        self.tree.heading('supplier', text='Поставщик', command=lambda: self.sort_by('supplier'))
        self.tree.column('supplier', width=100)
        self.tree.heading('price', text='Цена', command=lambda: self.sort_by('price'))
        self.tree.column('price', width=80, anchor='e')
        self.tree.heading('unit', text='Ед.изм.')
        self.tree.column('unit', width=60, anchor='center')
        self.tree.heading('stock', text='Кол-во', command=lambda: self.sort_by('stock'))
        self.tree.column('stock', width=60, anchor='e')
        self.tree.heading('discount', text='Скидка')
        self.tree.column('discount', width=60, anchor='center')
        self.tree.heading('final_price', text='Итоговая цена')
        self.tree.column('final_price', width=80, anchor='e')

        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        if self.is_admin:
            self.tree.bind('<Double-1>', self.on_double_click)

        self.tree.tag_configure('high_discount', background='#FFDEAD')
        self.tree.tag_configure('out_of_stock', background='lightblue')

    # Сортировка
    def sort_by(self, col):
        if self.order_by and self.order_by[0] == col:
            direction = 'DESC' if self.order_by[1] == 'ASC' else 'ASC'
        else:
            direction = 'ASC'
        self.order_by = (col, direction)
        self.load_products()

    # Загрузка продуктов
    def load_products(self):
        if not hasattr(self, 'tree'):
            return
        query = "SELECT * FROM products WHERE 1=1"
        params = []
        if hasattr(self, 'search_var'):
            search = self.search_var.get().strip()
            if search:
                query += " AND (name LIKE %s OR description LIKE %s OR article LIKE %s)"
                like = f"%{search}%"
                params.extend([like, like, like])
        if hasattr(self, 'supplier_var'):
            supplier = self.supplier_var.get()
            if supplier and supplier != "Все поставщики":
                query += " AND supplier = %s"
                params.append(supplier)
        if self.order_by:
            query += f" ORDER BY {self.order_by[0]} {self.order_by[1]}"

        products = self.db.fetch_all(query, params)
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.photo_images.clear()

        for prod in products:
            article = prod['article']
            photo_path = prod.get('photo_path')
            if photo_path and os.path.exists(photo_path):
                try:
                    img = Image.open(photo_path)
                except:
                    img = Image.open("resources/picture.png")
            else:
                img = Image.open("resources/picture.png")
            img = img.resize((64, 64), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self.photo_images[article] = photo

            discount = prod['discount'] or 0
            price = float(prod['price'])
            final_price = price * (1 - discount/100) if discount > 0 else price

            values = (
                article,
                prod['name'],
                prod['category'],
                prod['description'],
                prod['manufacturer'],
                prod['supplier'],
                f"{price:.2f}",
                prod['unit'],
                prod['stock'],
                f"{discount}%",
                f"{final_price:.2f}"
            )
            tags = ()
            if discount > 17:
                tags = ('high_discount',)
            if prod['stock'] == 0:
                tags = ('out_of_stock',) if not tags else ('high_discount', 'out_of_stock')
            self.tree.insert('', 'end', text='', image=self.photo_images[article], values=values, tags=tags)

    # Добавление продукта
    def add_product(self):
        form = ProductForm(self, self.db, mode='add')
        self.wait_window(form)
        self.load_products()

    # Действие при двойном клике
    def on_double_click(self, event):
        if not self.is_admin:
            return
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], 'values')
        article = values[0]
        form = ProductForm(self, self.db, mode='edit', article=article)
        self.wait_window(form)
        self.load_products()

    # Удаление продукта
    def delete_product(self):
        if not self.is_admin:
            return
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], 'values')
        article = values[0]
        in_order = self.db.fetch_one("SELECT COUNT(*) as cnt FROM order_items WHERE product_article = %s", (article,))
        if in_order and in_order['cnt'] > 0:
            messagebox.showerror("Ошибка", "Товар присутствует в заказах, удаление невозможно")
            return
        if messagebox.askyesno("Подтверждение", f"Удалить товар {article}?"):
            self.db.execute_query("DELETE FROM products WHERE article = %s", (article,))
            self.load_products()