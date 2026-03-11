import tkinter as tk
from tkinter import messagebox, ttk

try:
    from converter import convert_currency, get_available_currencies
    from logger import view_history
except ImportError:
    def get_available_currencies(): return ["USD", "UAH", "EUR", "PLN", "GBP"]
    def convert_currency(amount, from_curr, to_curr): return amount * 40.0
    def view_history(): return "1. 10 USD -> 400 UAH\n2. 5 EUR -> 210 UAH"

class CurrencyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Універсальний конвертер валют")
        self.root.geometry("450x450")
        self.currencies = get_available_currencies()

        tk.Label(root, text="Введіть суму:", font=("Arial", 10)).pack(pady=5)
        self.amount_entry = tk.Entry(root, font=("Arial", 12))
        self.amount_entry.pack(pady=5)

        frame_select = tk.Frame(root)
        frame_select.pack(pady=10)

        tk.Label(frame_select, text="З:").grid(row=0, column=0, padx=5)
        self.from_curr_cb = ttk.Combobox(frame_select, values=self.currencies, width=10)
        self.from_curr_cb.current(0)
        self.from_curr_cb.grid(row=0, column=1, padx=5)

        tk.Label(frame_select, text="В:").grid(row=0, column=2, padx=5)
        self.to_curr_cb = ttk.Combobox(frame_select, values=self.currencies, width=10)
        self.to_curr_cb.current(1)
        self.to_curr_cb.grid(row=0, column=3, padx=5)

        tk.Button(root, text="Конвертувати", command=self.handle_convert, 
                  bg="green", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

        self.result_label = tk.Label(root, text="Результат: -", font=("Arial", 14, "bold"))
        self.result_label.pack(pady=10)

        tk.Label(root, text="Історія операцій:").pack(pady=(20, 0))
        self.history_text = tk.Text(root, height=8, width=50)
        self.history_text.pack(pady=5, padx=10)
        
        tk.Button(root, text="Оновити історію", command=self.update_history_view).pack(pady=5)

    def handle_convert(self):
        try:
            amount = float(self.amount_entry.get())
            f_curr = self.from_curr_cb.get()
            t_curr = self.to_curr_cb.get()
            
            res = convert_currency(amount, f_curr, t_curr)
            self.result_label.config(text=f"{amount} {f_curr} = {res:.2f} {t_curr}")
            self.update_history_view()
        except ValueError:
            messagebox.showerror("Помилка", "Будь ласка, введіть число!")

    def update_history_view(self):
        self.history_text.delete('1.0', tk.END)
        history = view_history()
        self.history_text.insert(tk.END, history)

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyApp(root)
    root.mainloop()