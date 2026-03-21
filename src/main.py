import tkinter as tk
from tkinter import messagebox, ttk
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from converter import convert_currency, get_currency_list
    from logger import view_history, save_to_journal  # <--- Добавили сюда
except ImportError:
    def get_currency_list(): return ["Error"]
    def convert_currency(a, f, t): return 0.0
    def view_history(): return ""

class CurrencyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Converter")
        self.root.geometry("400x520")

        tk.Label(root, text="Сума:").pack(pady=5)
        self.amount_entry = tk.Entry(root, font=("Arial", 12))
        self.amount_entry.pack(pady=5)

        self.currencies = get_currency_list()
        
        tk.Label(root, text="З:").pack()
        self.from_curr = ttk.Combobox(root, values=self.currencies)
        self.from_curr.current(0)
        self.from_curr.pack(pady=5)

        tk.Label(root, text="В:").pack()
        self.to_curr = ttk.Combobox(root, values=self.currencies)
        self.to_curr.current(0)
        self.to_curr.pack(pady=5)

        tk.Button(root, text="Конвертувати", command=self.process, bg="#4CAF50", fg="white").pack(pady=15)

        self.result_label = tk.Label(root, text="-", font=("Arial", 12, "bold"))
        self.result_label.pack(pady=10)

        tk.Label(root, text="Історія:").pack(pady=(10, 0))
        self.history_area = tk.Text(root, height=10, width=45)
        self.history_area.pack(pady=5, padx=10)
        
        tk.Button(root, text="Оновити", command=self.refresh).pack(pady=5)

    def process(self):
        try:
            val = float(self.amount_entry.get())
            f, t = self.from_curr.get(), self.to_curr.get()
            res = convert_currency(val, f, t)
            save_to_journal(val, f, t, res)
            self.result_label.config(text=f"{val} {f} = {res:.2f} {t}")
            self.refresh()
        except ValueError:
            messagebox.showerror("Error", "Enter a number")

    def refresh(self):
        self.history_area.delete('1.0', tk.END)
        self.history_area.insert(tk.END, view_history())

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyApp(root)
    root.mainloop()