"""Телефонна книга: словник {ім'я: номер}, зберігається в JSON."""
from src.storage import load_json, save_json

DATA_FILE = "phonebook.json"


class InvalidPhoneError(ValueError):
    """Номер телефону некоректний."""


def normalize_phone(text):
    """Прибрати пробіли й дефіси; дозволено '+' на початку і 10–12 цифр.
    Інакше -> raise InvalidPhoneError("...").
    Приклад: "+380 50 123-45-67" -> "+380501234567".
    """
    cleaned = text.strip().replace(" ", "").replace("-", "")
    digits = cleaned[1:] if cleaned.startswith("+") else cleaned
    if not digits.isdigit() or not 10 <= len(digits) <= 12:
        raise InvalidPhoneError(f"«{text}» не схоже на номер (потрібно 10–12 цифр)")
    return cleaned


def add_contact(book, name, phone):
    """Додати або оновити контакт. Порожнє ім'я -> raise ValueError."""
    name = name.strip()
    if name == "":
        raise ValueError("ім'я не може бути порожнім")
    book[name] = normalize_phone(phone)


def find_contact(book, name):
    """Номер за точним ім'ям або None."""
    return book.get(name.strip())


def delete_contact(book, name):
    """Видалити контакт; True, якщо був, False, якщо не було."""
    return book.pop(name.strip(), None) is not None


def search_by_part(book, part):
    """Словник контактів, в імені яких є фрагмент part (без урахування регістру)."""
    found = {}
    for name, phone in book.items():
        if part.strip().lower() in name.lower():
            found[name] = phone
    return found


def load_book(path=DATA_FILE):
    """Завантажити книгу з JSON (немає файлу -> {})."""
    return load_json(path, {})


def save_book(book, path=DATA_FILE):
    """Зберегти книгу в JSON."""
    save_json(path, book)
