# Задание A2. Подсчёт и вывод предложений
import re


def split_sentences(text):
    """Разделяет текст после ., ! или ? и убирает лишние пробелы."""
    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", text.strip())
        if sentence.strip()
    ]


if __name__ == "__main__":
    text = input("Введите текст: ")
    sentences = split_sentences(text)

    for sentence in sentences:
        print(sentence)

    print("Предложений в тексте:", len(sentences))
