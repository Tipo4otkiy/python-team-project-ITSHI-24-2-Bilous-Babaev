import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LOG_PATH = os.path.join(BASE_DIR, "journal.txt")

def save_to_journal(amount: float, 
                    from_cur: str, 
                    to_cur: str, 
                    result: float, 
                    path: str = DEFAULT_LOG_PATH) -> None:
    """Зберігає одну операцію конвертації у журнал"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}]  {amount} {from_cur} -> {result} {to_cur}\n"

    try:
        # Используем полный путь
        with open(path, "a", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        print("Помилка: не вдалося зберегти запис у журнал!")

def load_journal(path: str = DEFAULT_LOG_PATH) -> list:
    """Зчитує всі записи з журналу операцій"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

def view_history(path: str = DEFAULT_LOG_PATH) -> str:
    """Повертає журнал у вигляді одного рядка"""
    lines = load_journal(path)
    if not lines:
        return "Журнал порожній."
    return "".join(lines)