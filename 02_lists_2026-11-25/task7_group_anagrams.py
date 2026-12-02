def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = {}
    for word in words:
        key = "".join(sorted(word.lower()))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)

    result = [sorted(group) for group in groups.values()]
    result.sort(key=len)
    return result


if __name__ == "__main__":
    examples = [
        (["eat", "tea", "tan", "ate", "nat", "bat"],
         [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
        (["a"], [["a"]]),
    ]

    for words, expected in examples:
        result = group_anagrams(words)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Слова: {words}")
        print(f"  → {result} {status}")
