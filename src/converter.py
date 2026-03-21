import json
import os

def load_rates(path: str = "rates.json") -> dict:
    """
    Завантажує курси валют з JSON-файлу.
    path: шлях до файлу з курсами
    return: словник курсів відносно USD
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Помилка: файл курсів '{path}' не знайдено!")
        return {}
    except json.JSONDecodeError:
        print("Помилка: невірний формат файлу курсів!")
        return {}


def convert(amount: float, from_cur: str, to_cur: str, rates: dict) -> float:
    """
    Конвертує суму з однієї валюти в іншу через базову (USD).

    amount: сума для конвертації
    from_cur: валюта джерела (наприклад 'USD')
    to_cur: валюта результату (наприклад 'UAH')
    rates: словник курсів відносно USD

    """
    from_cur = from_cur.upper()
    to_cur = to_cur.upper()

    if from_cur not in rates:
        raise ValueError(f"Невідома валюта: {from_cur}")
    if to_cur not in rates:
        raise ValueError(f"Невідома валюта: {to_cur}")
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")

    in_usd = amount / rates[from_cur]
    result = in_usd * rates[to_cur]
    return round(result, 2)


def get_available_currencies(rates: dict) -> list:
    """
    Повертає відсортований список доступних валют.

    :param rates: словник курсів
    :return: список назв валют
    """
    return sorted(rates.keys())

# Завантажуємо курси один раз при імпорті модуля

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
rates_path = os.path.join(BASE_DIR, "rates.json")
_rates = load_rates(rates_path)


def convert_currency(amount: float, from_cur: str, to_cur: str) -> float:
    """Обгортка для виклику з інтерфейсу."""
    return convert(amount, from_cur, to_cur, _rates)


def get_currency_list() -> list:
    """Обгортка для виклику з інтерфейсу."""
    return get_available_currencies(_rates)