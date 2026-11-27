"""Читання й запис даних у файли: JSON і CSV."""
import csv
import json


def load_json(path, default):
    """Прочитати JSON-файл і повернути дані.
    Якщо файлу немає — повернути default.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        print(f"Файл {path} пошкоджений, починаємо з порожніх даних.")
        return default


def save_json(path, data):
    """Записати дані у JSON-файл (ensure_ascii=False, indent=2)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_csv(path):
    """Прочитати CSV як список словників (csv.DictReader). Немає файлу -> []."""
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def save_csv(path, rows, fieldnames):
    """Записати список словників у CSV із заголовками (csv.DictWriter)."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
