# Задание A3. Создание аббревиатуры


def make_abbreviation(text):
    """Берёт первые буквы слов длиной не менее 3 символов."""
    words = text.split()
    letters = [word[0].upper() for word in words if len(word) >= 3]
    return "".join(letters)


if __name__ == "__main__":
    text = input("Введите слова: ")
    print("Аббревиатура:", make_abbreviation(text))
