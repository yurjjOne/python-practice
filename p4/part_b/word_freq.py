"""Частотний словник слів."""

PUNCTUATION = ".,!?;:—-()«»\"'"


def count_words(text):
    """Словник {слово: кількість} без урахування регістру і розділових знаків."""
    for ch in PUNCTUATION:
        text = text.replace(ch, " ")
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts, n):
    """n найчастіших слів; за однакової частоти — за алфавітом.
    Підказка: sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    """
    items = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return items[:n]


if __name__ == "__main__":
    with open("text.txt", "r", encoding="utf-8") as f:
        counts = count_words(f.read())
    for word, number in top_words(counts, 5):
        print(f"{word}: {number}")
