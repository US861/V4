import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

# Класс для работы с базой данных
class Database:
    def __init__(self):
        self.connection = None
        self.connect()

    # Подключение к базе данных
    def connect(self):
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
        except Error as e:
            print(f"Ошибка подключения к MySQL: {e}")

    # Запрос
    def execute_query(self, query, params=None):
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            self.connection.commit()
            return cursor
        except Error as e:
            print(f"Ошибка выполнения запроса: {e}")
            self.connection.rollback()
            return None
        finally:
            cursor.close()

    def fetch_all(self, query, params=None):
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            result = cursor.fetchall()
            return result
        except Error as e:
            print(f"Ошибка получения данных: {e}")
            return None
        finally:
            cursor.close()

    def fetch_one(self, query, params=None):
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"Ошибка получения данных: {e}")
            return None
        finally:
            cursor.close()