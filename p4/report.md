# Звіт про практичну роботу П4

**Студент:** Михайлюк Юрій, група МІТ-1026г  
**Команда / репозиторій:** https://github.com/yurjjOne/grade-journal  
**Частини А і Б:** https://github.com/yurjjOne/python-practice/tree/main/p4

## Що зроблено

| Завдання | Що зроблено | Що не вдалося |
|---|---|---|
| А1. Журнал витрат | Зроблено повністю: `InvalidAmountError`, `parse_amount` (кома й крапка, ≤ 0 → помилка), `add_expense`, `summary_by_category`, `save_expenses` / `load_expenses` (зіпсований рядок пропускається з повідомленням) | — |
| А2. Телефонна книга | Зроблено повністю: `InvalidPhoneError`, `normalize_phone` (10–12 цифр, необов'язковий `+`), `add_contact`, `find_contact`, `delete_contact`, `search_by_part`, `save_book` / `load_book` | — |
| А3. Модулі та main.py | Зроблено повністю: `src/storage.py` (4 функції, `encoding="utf-8"`, `ensure_ascii=False`, `newline=""`), меню 0–5 у `main.py` з `try … except ValueError as error` | — |
| Б. Вправи | Усі три: Б1 `grades_stats.py`, Б2 `palindrome.py`, Б3 `word_freq.py`; вивід збігається з очікуваним у завданні | — |
| В. Командна робота | Репозиторій `grade-journal` (MVP «Журнал оцінок»), README / CONTRIBUTING / .gitignore / шаблон PR, 5 Issues, 7 гілок `feature/…`, 7 Pull Request (усі злиті), вправа з конфліктом, дошка Projects | Напарника в команду не знайшов, тому немає рев'ю й Approve від колеги: PR зливав сам. Захист гілки `main` не вмикав |

Результат `python selfcheck.py`: «Пройдено 11 з 11».

Ручна перевірка `python main.py` за сценарієм з методички: сума `абв` → «Помилка: «абв» не схоже на число», телефон `123` → «Помилка: «123» не схоже на номер (потрібно 10–12 цифр)», пункт `9` → «Невідомий пункт меню…», після перезапуску витрати й контакти на місці (`expenses.csv`, `phonebook.json`).

## Помилки, які я зустрів і як виправив

1. **Помилка:** `✗ parse_amount('12,5') -> 12.5 -> AssertionError отримано None, очікувалось 12.5` (і далі ще 9 таких рядків, «Пройдено 1 з 11»)  
   **Причина:** у заготовці функції містили лише `pass`, тому поверталося `None`.  
   **Як виправив:** спершу написав `src/storage.py`, потім `expenses.py` і `phonebook.py`; після кожного файлу запускав `selfcheck.py`, поки не стало 11 з 11.
2. **Помилка:** у Б3 частотний словник рахував `python,` і `python` як різні слова, а `програми!` і `програми:` як два окремі слова (`python: 2` замість `python: 3`).  
   **Причина:** текст розбивався через `split()` до того, як прибирались розділові знаки.  
   **Як виправив:** спершу в циклі замінюю кожен знак із `PUNCTUATION` на пробіл, потім роблю `text.lower().split()`. Тепер вивід `python: 3`, `програми: 2`, `прості: 2`.
3. **Помилка:** `This branch has conflicts that must be resolved` у PR #12.  
   **Причина:** гілки `feature/readme-a` і `feature/readme-b` змінили той самий рядок опису в README, а `feature/readme-a` вже злили в `main`.  
   **Як виправив:** у редакторі конфліктів GitHub прибрав маркери `<<<<<<<`, `=======`, `>>>>>>>` і залишив об'єднаний текст з обох варіантів, потім Mark as resolved → Commit merge → Merge pull request.

## Командна робота

- **Мої Issues:** #1 — Створити структуру проєкту: main.py, пакет src; #2 — Меню в main.py: «Додати», «Показати», «Вийти»; #3 — Додавання запису з перевіркою введення (try/except); #4 — Збереження й завантаження журналу в JSON; #5 — Показ журналу і середній бал студентів. Усі закриті через `Closes #N`.
- **Мої гілки:** `feature/project-structure`, `feature/menu`, `feature/add-record`, `feature/save-to-file`, `feature/show-and-summary`, `feature/readme-a`, `feature/readme-b`
- **Мої Pull Request:**
  - https://github.com/yurjjOne/grade-journal/pull/6 (Closes #1)
  - https://github.com/yurjjOne/grade-journal/pull/7 (Closes #2)
  - https://github.com/yurjjOne/grade-journal/pull/8 (Closes #3)
  - https://github.com/yurjjOne/grade-journal/pull/9 (Closes #4)
  - https://github.com/yurjjOne/grade-journal/pull/10 (Closes #5)
  - https://github.com/yurjjOne/grade-journal/pull/11 і https://github.com/yurjjOne/grade-journal/pull/12 (вправа з конфліктом)
- **Кількість моїх комітів:** 15 (2 підготовчі в `main` до початку роботи в гілках, 12 у гілках `feature/…`, 1 коміт розв'язання конфлікту), без урахування merge-комітів PR.
- **PR колеги, який я рецензував:** немає. Напарника в команду не знайшов, тому рев'ю й Approve відсутні.
- **Чи був конфлікт:** так, у PR #12 (README). Розв'язав, як описано в пункті 3 розділу «Помилки».
- **Дошка Projects:** «grade-journal — дошка задач» (Board, колонки Todo / In Progress / Done), прив'язана до репозиторію; усі 5 Issues у колонці Done.

## Мій внесок у проєкт

Увесь код і налаштування репозиторію `grade-journal` зроблені мною, бо працював без команди. Я розбив MVP на 5 Issues і виконав кожен в окремій гілці через Pull Request. MVP у `main` запускається: меню, додавання оцінки з перевіркою (0–100), збереження в `journal.json`, показ журналу й середнього бала. Тести `python test_records.py` проходять. Інакше: знайшов би напарника заздалегідь, щоб пройти рев'ю, і увімкнув би захист `main`, щоб PR зливав не автор.
