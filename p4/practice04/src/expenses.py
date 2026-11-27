"""Журнал витрат: додавання, підсумок за категоріями, збереження в CSV."""
from src.storage import load_csv, save_csv

DATA_FILE = "expenses.csv"
FIELDS = ["category", "amount", "note"]


class InvalidAmountError(ValueError):
    """Сума витрати некоректна."""


def parse_amount(text):
    """Перетворити текст на додатне число ("12,5" -> 12.5).
    Не число або <= 0 -> raise InvalidAmountError("...").
    """
    try:
        amount = float(text.strip().replace(",", "."))
    except ValueError:
        raise InvalidAmountError(f"«{text}» не схоже на число")
    if amount <= 0:
        raise InvalidAmountError("сума має бути більшою за нуль")
    return amount


def add_expense(expenses, category, amount, note=""):
    """Додати витрату — словник {"category":..., "amount":..., "note":...} — у список.
    Порожня категорія -> raise ValueError.
    """
    category = category.strip()
    if category == "":
        raise ValueError("категорія не може бути порожньою")
    expenses.append({"category": category, "amount": amount, "note": note.strip()})


def summary_by_category(expenses):
    """Повернути словник {категорія: сума}."""
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0) + item["amount"]
    return totals


def load_expenses(path=DATA_FILE):
    """Прочитати витрати з CSV. amount у файлі — текст, перетворіть на float.
    Зіпсований рядок — пропустити з повідомленням (try/except).
    """
    expenses = []
    for row in load_csv(path):
        try:
            amount = float(row["amount"])
        except (KeyError, TypeError, ValueError):
            print("Пропущено зіпсований рядок:", row)
            continue
        expenses.append({"category": row.get("category") or "",
                         "amount": amount,
                         "note": row.get("note") or ""})
    return expenses


def save_expenses(expenses, path=DATA_FILE):
    """Зберегти витрати в CSV."""
    save_csv(path, expenses, FIELDS)
