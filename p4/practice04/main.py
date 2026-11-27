"""Головний файл: меню, яке поєднує журнал витрат і телефонну книгу."""
from src import expenses as ex
from src import phonebook as pb

MENU = """
=== Меню ===
1. Додати витрату
2. Підсумок витрат за категоріями
3. Додати контакт
4. Знайти контакт
5. Видалити контакт
0. Вийти
"""


def main():
    expenses = ex.load_expenses()
    book = pb.load_book()
    while True:
        print(MENU)
        choice = input("Ваш вибір: ").strip()
        try:
            if choice == "1":
                category = input("Категорія: ")
                amount = ex.parse_amount(input("Сума: "))
                note = input("Нотатка (можна порожню): ")
                ex.add_expense(expenses, category, amount, note)
                ex.save_expenses(expenses)
                print("Витрату збережено.")
            elif choice == "2":
                totals = ex.summary_by_category(expenses)
                if not totals:
                    print("Витрат ще немає.")
                else:
                    for cat, total in sorted(totals.items()):
                        print(f"{cat}: {total:.2f}")
            elif choice == "3":
                pb.add_contact(book, input("Ім'я: "), input("Телефон: "))
                pb.save_book(book)
                print("Контакт збережено.")
            elif choice == "4":
                found = pb.search_by_part(book, input("Частина імені: "))
                if not found:
                    print("Нічого не знайдено.")
                else:
                    for name, phone in found.items():
                        print(f"{name}: {phone}")
            elif choice == "5":
                if pb.delete_contact(book, input("Ім'я: ")):
                    pb.save_book(book)
                    print("Контакт видалено.")
                else:
                    print("Такого контакту немає.")
            elif choice == "0":
                print("До побачення!")
                break
            else:
                print("Невідомий пункт меню, оберіть число від 0 до 5.")
        except ValueError as error:
            print("Помилка:", error)


if __name__ == "__main__":
    main()
