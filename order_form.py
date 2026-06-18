import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class OrderForm(tk.Toplevel):
    # Окно добавления/редактирования заказа
    def __init__(self, parent, db, mode='add', order_id=None):
        super().__init__(parent)
        self.parent = parent
        self.db = db
        self.mode = mode
        self.order_id = order_id
        self.order_items = []  # список {'article', 'name', 'quantity'}
        self.title("Заказ" if mode == 'add' else "Редактирование заказа")
        self.geometry("700x700")
        self.resizable(False, False)
        self.setup_ui()
        if mode == 'edit' and order_id:
            self.load_data()

    def setup_ui(self):
        main_frame = tk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        fields_frame = tk.Frame(main_frame)
        fields_frame.pack(fill=tk.X, pady=5)

        row = 0
        if self.mode == 'edit':
            tk.Label(fields_frame, text="Номер заказа:").grid(row=row, column=0, sticky='e')
            self.order_number_label = tk.Label(fields_frame, text="")
            self.order_number_label.grid(row=row, column=1, sticky='w')
            row += 1

        tk.Label(fields_frame, text="Дата заказа (ГГГГ-ММ-ДД):").grid(row=row, column=0, sticky='e', pady=2)
        self.order_date_entry = tk.Entry(fields_frame)
        self.order_date_entry.grid(row=row, column=1, sticky='w', padx=5)
        row += 1

        tk.Label(fields_frame, text="Дата выдачи (ГГГГ-ММ-ДД):").grid(row=row, column=0, sticky='e', pady=2)
        self.delivery_date_entry = tk.Entry(fields_frame)
        self.delivery_date_entry.grid(row=row, column=1, sticky='w', padx=5)
        row += 1

        tk.Label(fields_frame, text="Пункт выдачи:").grid(row=row, column=0, sticky='e', pady=2)
        self.pickup_var = tk.StringVar()
        pickup_points = self.db.fetch_all("SELECT id, address FROM pickup_points")
        self.pickup_combo = ttk.Combobox(fields_frame, textvariable=self.pickup_var,
                                         values=[p['address'] for p in pickup_points], state='readonly')
        self.pickup_combo.grid(row=row, column=1, sticky='w', padx=5)
        row += 1

        tk.Label(fields_frame, text="Клиент:").grid(row=row, column=0, sticky='e', pady=2)
        self.client_var = tk.StringVar()
        clients = self.db.fetch_all("SELECT id, full_name FROM users WHERE role = 'Авторизированный клиент'")
        self.client_combo = ttk.Combobox(fields_frame, textvariable=self.client_var,
                                         values=[c['full_name'] for c in clients], state='readonly')
        self.client_combo.grid(row=row, column=1, sticky='w', padx=5)
        row += 1

        tk.Label(fields_frame, text="Код получения:").grid(row=row, column=0, sticky='e', pady=2)
        self.code_entry = tk.Entry(fields_frame)
        self.code_entry.grid(row=row, column=1, sticky='w', padx=5)
        row += 1

        tk.Label(fields_frame, text="Статус:").grid(row=row, column=0, sticky='e', pady=2)
        self.status_var = tk.StringVar()
        self.status_combo = ttk.Combobox(fields_frame, textvariable=self.status_var,
                                         values=['Новый', 'Завершен'], state='readonly')
        self.status_combo.grid(row=row, column=1, sticky='w', padx=5)

        # Детали заказа
        tk.Label(main_frame, text="Товары в заказе:").pack(anchor='w', pady=5)
        self.items_tree = ttk.Treeview(main_frame, columns=('article', 'name', 'quantity'), show='headings', height=5)
        self.items_tree.heading('article', text='Артикул')
        self.items_tree.heading('name', text='Наименование')
        self.items_tree.heading('quantity', text='Количество')
        self.items_tree.column('article', width=80)
        self.items_tree.column('name', width=200)
        self.items_tree.column('quantity', width=80)
        self.items_tree.pack(fill=tk.BOTH, expand=True, pady=5)

        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=5)
        tk.Button(btn_frame, text="Добавить товар", command=self.add_item).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Удалить товар", command=self.remove_item).pack(side=tk.LEFT, padx=5)

        save_frame = tk.Frame(main_frame)
        save_frame.pack(pady=10)
        tk.Button(save_frame, text="Сохранить", command=self.save).pack(side=tk.LEFT, padx=5)
        tk.Button(save_frame, text="Отмена", command=self.destroy).pack(side=tk.LEFT, padx=5)

    def load_data(self):
        order = self.db.fetch_one("SELECT * FROM orders WHERE id = %s", (self.order_id,))
        if not order:
            messagebox.showerror("Ошибка", "Заказ не найден")
            self.destroy()
            return
        self.order_number_label.config(text=str(order['order_number']))
        self.order_date_entry.insert(0, str(order['order_date']))
        self.delivery_date_entry.insert(0, str(order['delivery_date']))

        pickup = self.db.fetch_one("SELECT address FROM pickup_points WHERE id = %s", (order['pickup_point_id'],))
        if pickup:
            self.pickup_var.set(pickup['address'])
        client = self.db.fetch_one("SELECT full_name FROM users WHERE id = %s", (order['client_user_id'],))
        if client:
            self.client_var.set(client['full_name'])
        self.code_entry.insert(0, order['pickup_code'] or '')
        self.status_var.set(order['status'])

        # Загружаем товары заказа
        items = self.db.fetch_all("SELECT product_article, quantity FROM order_items WHERE order_id = %s", (self.order_id,))
        for item in items:
            product = self.db.fetch_one("SELECT name FROM products WHERE article = %s", (item['product_article'],))
            name = product['name'] if product else 'Неизвестно'
            self.order_items.append({'article': item['product_article'], 'name': name, 'quantity': item['quantity']})
            self.items_tree.insert('', 'end', values=(item['product_article'], name, item['quantity']))

    def add_item(self):
        win = tk.Toplevel(self)
        win.title("Добавить товар")
        win.geometry("400x200")
        win.resizable(False, False)

        tk.Label(win, text="Артикул:").grid(row=0, column=0, padx=5, pady=5)
        article_entry = tk.Entry(win)
        article_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(win, text="Количество:").grid(row=1, column=0, padx=5, pady=5)
        quantity_entry = tk.Entry(win)
        quantity_entry.grid(row=1, column=1, padx=5, pady=5)

        def add():
            article = article_entry.get().strip()
            quantity_str = quantity_entry.get().strip()
            if not article or not quantity_str:
                messagebox.showerror("Ошибка", "Заполните все поля")
                return
            try:
                quantity = int(quantity_str)
                if quantity <= 0:
                    raise ValueError
            except:
                messagebox.showerror("Ошибка", "Количество должно быть положительным числом")
                return
            product = self.db.fetch_one("SELECT name FROM products WHERE article = %s", (article,))
            if not product:
                messagebox.showerror("Ошибка", "Товар с таким артикулом не найден")
                return
            for item in self.order_items:
                if item['article'] == article:
                    messagebox.showerror("Ошибка", "Товар уже добавлен в заказ")
                    return
            name = product['name']
            self.order_items.append({'article': article, 'name': name, 'quantity': quantity})
            self.items_tree.insert('', 'end', values=(article, name, quantity))
            win.destroy()

        tk.Button(win, text="Добавить", command=add).grid(row=2, column=0, columnspan=2, pady=10)
        win.grab_set()

    def remove_item(self):
        selected = self.items_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите товар для удаления")
            return
        values = self.items_tree.item(selected[0], 'values')
        article = values[0]
        self.order_items = [item for item in self.order_items if item['article'] != article]
        self.items_tree.delete(selected[0])

    def save(self):
        order_date = self.order_date_entry.get().strip()
        delivery_date = self.delivery_date_entry.get().strip()
        pickup_address = self.pickup_var.get().strip()
        client_name = self.client_var.get().strip()
        pickup_code = self.code_entry.get().strip()
        status = self.status_var.get().strip()

        if not all([order_date, delivery_date, pickup_address, client_name, status]):
            messagebox.showerror("Ошибка", "Все поля обязательны для заполнения")
            return

        try:
            datetime.strptime(order_date, '%Y-%m-%d')
            datetime.strptime(delivery_date, '%Y-%m-%d')
        except:
            messagebox.showerror("Ошибка", "Даты должны быть в формате ГГГГ-ММ-ДД")
            return

        if not self.order_items:
            messagebox.showerror("Ошибка", "Добавьте хотя бы один товар в заказ")
            return

        pickup = self.db.fetch_one("SELECT id FROM pickup_points WHERE address = %s", (pickup_address,))
        if not pickup:
            messagebox.showerror("Ошибка", "Пункт выдачи не найден. Сначала добавьте его в справочник.")
            return
        pickup_point_id = pickup['id']

        client = self.db.fetch_one("SELECT id FROM users WHERE full_name = %s AND role = 'Авторизированный клиент'", (client_name,))
        if not client:
            messagebox.showerror("Ошибка", "Клиент не найден. Сначала добавьте его в справочник.")
            return
        client_user_id = client['id']

        if self.mode == 'add':
            max_num = self.db.fetch_one("SELECT MAX(order_number) as max FROM orders")
            order_number = (max_num['max'] or 0) + 1

            query_order = """INSERT INTO orders (order_number, order_date, delivery_date, pickup_point_id, client_user_id, pickup_code, status)
                             VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            cursor = self.db.execute_query(query_order, (order_number, order_date, delivery_date, pickup_point_id, client_user_id, pickup_code, status))
            if not cursor:
                return
            order_id = cursor.lastrowid

            for item in self.order_items:
                self.db.execute_query("INSERT INTO order_items (order_id, product_article, quantity) VALUES (%s, %s, %s)",
                                      (order_id, item['article'], item['quantity']))
            messagebox.showinfo("Успех", "Заказ добавлен")
        else:
            query_order = """UPDATE orders SET order_date=%s, delivery_date=%s, pickup_point_id=%s, client_user_id=%s, pickup_code=%s, status=%s
                             WHERE id=%s"""
            self.db.execute_query(query_order, (order_date, delivery_date, pickup_point_id, client_user_id, pickup_code, status, self.order_id))
            self.db.execute_query("DELETE FROM order_items WHERE order_id = %s", (self.order_id,))
            for item in self.order_items:
                self.db.execute_query("INSERT INTO order_items (order_id, product_article, quantity) VALUES (%s, %s, %s)",
                                      (self.order_id, item['article'], item['quantity']))
            messagebox.showinfo("Успех", "Заказ обновлён")
        self.destroy()