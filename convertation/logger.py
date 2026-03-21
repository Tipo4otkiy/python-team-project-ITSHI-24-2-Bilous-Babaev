from datetime import datetime

def save_to_journal(amount: float,
    from_cur: str,
    to_cur: str,
    result: float,
    path: str = "data/journal.txt") -> None:
    """
    Зберігає одну операцію конвертації у журнал
    amount: початкова сума
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}]  {amount} {from_cur} -> {result} {to_cur}\n"

    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        print("Помилка: не вдалося зберегти запис у журнал!")


def load_journal(path: str = "data/journal.txt") -> list:
    """
    Зчитує всі записи з журналу операцій
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

def view_history(path: str = "data/journal.txt") -> str:
    """
    Повертає журнал у вигляді одного рядка для відображення в інтерфейсі
    """
    lines = load_journal(path)
    if not lines:
        return "Журнал порожній."
    return "".join(lines)