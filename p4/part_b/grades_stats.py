"""Статистика оцінок."""


def read_grades(path):
    """Повернути (оцінки, зіпсовані_рядки). Оцінка — ціле від 0 до 100.
    Порожні рядки ігноруємо.
    """
    grades = []
    bad = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text == "":
                continue
            try:
                value = int(text)
            except ValueError:
                bad.append(text)
                continue
            if not 0 <= value <= 100:
                bad.append(text)
                continue
            grades.append(value)
    return grades, bad


def stats(grades):
    """Словник: count, average, max, min, above_average, top3 (3 найбільші)."""
    average = sum(grades) / len(grades)
    above = 0
    for g in grades:
        if g > average:
            above += 1
    return {
        "count": len(grades),
        "average": average,
        "max": max(grades),
        "min": min(grades),
        "above_average": above,
        "top3": sorted(grades, reverse=True)[:3],
    }


if __name__ == "__main__":
    good, bad = read_grades("grades.txt")
    if not good:
        print("Немає жодної правильної оцінки.")
    else:
        result = stats(good)
        print(f"Оцінок: {result['count']}")
        print(f"Середня: {result['average']:.2f}")
        print(f"Найбільша: {result['max']}, найменша: {result['min']}")
        print(f"Вище середньої: {result['above_average']}")
        print(f"Трійка найкращих: {result['top3']}")
    if bad:
        print("Пропущені рядки:", bad)
