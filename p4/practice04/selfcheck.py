"""Самоперевірка частини А. Запускайте з папки practice04:  python selfcheck.py

Скрипт перевіряє ваші функції й показує ✓ або ✗. Він нічого не змінює у ваших файлах
(тимчасові файли створюються й видаляються).
"""
import os
import tempfile

results = []


def check(name, func):
    """Виконати func(); якщо вона не викликала помилку — тест пройдено."""
    try:
        func()
        print("✓", name)
        results.append(True)
    except Exception as error:  # тут ловимо все, щоб показати причину
        print("✗", name, "->", type(error).__name__, error)
        results.append(False)


def raises(error_type, func, *args):
    """Переконатися, що func(*args) викликає помилку потрібного типу."""
    try:
        func(*args)
    except error_type:
        return
    raise AssertionError(f"очікувалась {error_type.__name__}")


def _eq(a, b):
    assert a == b, f"отримано {a!r}, очікувалось {b!r}"


def _true(x):
    assert x


from src import expenses as ex
from src import phonebook as pb
from src import storage as st

# ---- журнал витрат
check("parse_amount('12,5') -> 12.5", lambda: _eq(ex.parse_amount("12,5"), 12.5))
check("parse_amount('abc') -> InvalidAmountError", lambda: raises(ex.InvalidAmountError, ex.parse_amount, "abc"))
check("parse_amount('0') -> InvalidAmountError", lambda: raises(ex.InvalidAmountError, ex.parse_amount, "0"))
check("parse_amount('-3') -> InvalidAmountError", lambda: raises(ex.InvalidAmountError, ex.parse_amount, "-3"))
check("InvalidAmountError — різновид ValueError", lambda: _true(issubclass(ex.InvalidAmountError, ValueError)))


def t_summary():
    data = []
    ex.add_expense(data, "їжа", 100.0, "обід")
    ex.add_expense(data, "транспорт", 30.0)
    ex.add_expense(data, "їжа", 50.5)
    _eq(ex.summary_by_category(data), {"їжа": 150.5, "транспорт": 30.0})


def t_csv_roundtrip():
    data = []
    ex.add_expense(data, "їжа", 12.5, "кава, велика")
    ex.add_expense(data, "книги", 300.0)
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "e.csv")
        ex.save_expenses(data, path)
        _eq(ex.load_expenses(path), data)


def t_missing_csv():
    _eq(ex.load_expenses("немає_такого_файлу.csv"), [])


check("summary_by_category підсумовує за категоріями", t_summary)
check("save_expenses / load_expenses (кома в нотатці, кирилиця)", t_csv_roundtrip)
check("load_expenses без файлу -> []", t_missing_csv)

# ---- телефонна книга


def t_phone():
    _eq(pb.normalize_phone("+380 50 123-45-67"), "+380501234567")
    _eq(pb.normalize_phone("050 123 45 67"), "0501234567")
    raises(pb.InvalidPhoneError, pb.normalize_phone, "12345")
    raises(pb.InvalidPhoneError, pb.normalize_phone, "05012345ab")


def t_book():
    book = {}
    pb.add_contact(book, "Олена", "0501234567")
    pb.add_contact(book, "Олексій", "0671234567")
    _eq(pb.find_contact(book, "Олена"), "0501234567")
    _eq(pb.find_contact(book, "Немає"), None)
    _eq(sorted(pb.search_by_part(book, "ОЛЕ")), ["Олексій", "Олена"])
    _eq(pb.delete_contact(book, "Олена"), True)
    _eq(pb.delete_contact(book, "Олена"), False)
    raises(ValueError, pb.add_contact, book, "   ", "0501234567")


def t_json():
    book = {"Іван": "0501234567"}
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "b.json")
        pb.save_book(book, path)
        with open(path, encoding="utf-8") as f:
            assert "Іван" in f.read(), "кирилиця має лишатись читабельною (ensure_ascii=False)"
        _eq(pb.load_book(path), book)
        _eq(pb.load_book(os.path.join(folder, "нема.json")), {})
        with open(path, "w", encoding="utf-8") as f:
            f.write("{ зіпсовано")
        _eq(pb.load_book(path), {})


check("normalize_phone", t_phone)
check("add/find/search/delete контакту", t_book)
check("save_book / load_book (JSON, немає файлу, зіпсований файл)", t_json)

print()
print(f"Пройдено {sum(results)} з {len(results)}")
