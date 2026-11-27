"""Паліндром."""


def is_palindrome(text):
    """True, якщо текст однаково читається з обох боків
    (враховуємо лише літери й цифри, регістр не важливий).
    """
    cleaned = ""
    for ch in text:
        if ch.isalnum():
            cleaned += ch.lower()
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    for phrase in ["Око", "Де помити мопед", "Козак з казок", "Python",
                   "Піп!", "А", "Кіт ліг"]:
        print(f"{phrase!r}: {is_palindrome(phrase)}")
