import tkinter as tk
from tkinter import ttk, messagebox
from order_form import OrderForm

class OrdersView(tk.Frame):
    # Виджет для отображения списка заказов
    def __init__(self, parent, user, db):
        super().__init__(parent)
        self.user = user
        self.db = db
        self.is_admin = user and user['role'] == 'Администратор' if user else False
        self.setup_ui()
        self.load_orders()

    # Загрузка интерфейса
    def setup_ui(self):
        if self.is_admin:
            btn_frame = tk.Frame(self)
            btn_frame.pack(fill=tk.X, pady=5)
            tk.Button(btn_frame, text="Добавить заказ", command=self.add_order,
                      bg="#DEB887").pack(side=tk.RIGHT, padx=5)
            tk.Button(btn_frame, text="Удалить заказ", command=self.delete_order,
                      bg="#DEB887").pack(side=tk.RIGHT, padx=5)

        columns = ('order_number', 'order_date', 'delivery_date', 'pickup_address', 'client', 'pickup_code', 'status')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        self.tree.heading('order_number', text='Номер заказа')
        self.tree.column('order_number', width=100)
        self.tree.heading('order_date', text='Дата заказа')
        self.tree.column('order_date', width=120)
        self.tree.heading('delivery_date', text='Дата выдачи')
        self.tree.column('delivery_date', width=120)
        self.tree.heading('pickup_address', text='Пункт выдачи')
        self.tree.column('pickup_address', width=200)
        self.tree.heading('client', text='Клиент')
        self.tree.column('client', width=200)
        self.tree.heading('pickup_code', text='Код')
        self.tree.column('pickup_code', width=80)
        self.tree.heading('status', text='Статус')
        self.tree.column('status', width=100)

        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        if self.is_admin:
            self.tree.bind('<Double-1>', self.on_double_click)

    # Загрузка заказов
    def load_orders(self):
        query = """
            SELECT o.id, o.order_number, o.order_date, o.delivery_date,
                   p.address as pickup_address, u.full_name as client,
                   o.pickup_code, o.status
            FROM orders o
            JOIN pickup_points p ON o.pickup_point_id = p.id
            JOIN users u ON o.client_user_id = u.id
            ORDER BY o.order_number
        """
        orders = self.db.fetch_all(query)
        for item in self.tree.get_children():
            self.tree.delete(item)
        for order in orders:
            values = (
                order['order_number'],
                order['order_date'],
                order['delivery_date'],
                order['pickup_address'],
                order['client'],
                order['pickup_code'],
                order['status']
            )
            self.tree.insert('', 'end', values=values, tags=(str(order['id']),))

    # Добавление заказа
    def add_order(self):
        form = OrderForm(self, self.db, mode='add')
        self.wait_window(form)
        self.load_orders()

    # Действие при двойном клике
    def on_double_click(self, event):
        if not self.is_admin:
            return
        selected = self.tree.selection()
        if not selected:
            return
        order_id = self.tree.item(selected[0], 'tags')[0]
        form = OrderForm(self, self.db, mode='edit', order_id=order_id)
        self.wait_window(form)
        self.load_orders()

    # Удаление заказа
    def delete_order(self):
        if not self.is_admin:
            return
        selected = self.tree.selection()
        if not selected:
            return
        order_id = self.tree.item(selected[0], 'tags')[0]
        if messagebox.askyesno("Подтверждение", "Удалить заказ?"):
            self.db.execute_query("DELETE FROM orders WHERE id = %s", (order_id,))
            self.load_orders()