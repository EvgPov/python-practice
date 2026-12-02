def longest_common_prefix(words: list[str]) -> str:
    if not words:
        return ""

    words = [word.lower() for word in words]
    first_word = words[0]

    for i in range(len(first_word)):
        for word in words[1:]:
            if i == len(word) or word[i] != first_word[i]:
                return first_word[:i]

    return first_word


if __name__ == "__main__":
    examples = [
        (["flight", "fLat", "FLOW", "flexible"], "fl"),
        (["hexlet", "Pycharm", "programming", "python", "SOFTWARE"], ""),
    ]

    for words, expected in examples:
        result = longest_common_prefix(words)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Слова: {words} → {result!r} (ожидалось {expected!r}) {status}")
