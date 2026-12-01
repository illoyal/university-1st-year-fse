# Задание A1. Удаление текста в круглых скобках

def shorten_text(text):
    """Удаляет фрагменты в круглых скобках, включая сами скобки."""
    result = []
    depth = 0

    for char in text:
        if char == "(":
            depth += 1
        elif char == ")" and depth > 0:
            depth -= 1
        elif depth == 0:
            result.append(char)

    # Убираем лишние пробелы, которые могли появиться после удаления.
    cleaned = " ".join("".join(result).split())
    return cleaned.replace(" .", ".").replace(" ,", ",").replace(" !", "!").replace(" ?", "?").replace(" :", ":").replace(" ;", ";")


if __name__ == "__main__":
    source = input("Введите текст: ")
    print("Укороченный текст:", shorten_text(source))
