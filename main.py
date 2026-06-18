import tkinter as tk
from tkinter import font
from login import LoginWindow

def main():
    root = tk.Tk()
    # Устанавливаем шрифт Arial глобально
    default_font = font.nametofont("TkDefaultFont")
    default_font.configure(family="Arial")
    app = LoginWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()