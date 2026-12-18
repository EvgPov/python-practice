def is_symmetric(tree: list[int | None]) -> bool:
    def value(i: int) -> int | None:
        return tree[i] if i < len(tree) else None

    def mirror(i: int, j: int) -> bool:
        a = value(i)
        b = value(j)

        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        if a != b:
            return False

        return mirror(2 * i + 1, 2 * j + 2) and mirror(2 * i + 2, 2 * j + 1)

    return mirror(1, 2)

if __name__ == "__main__":
    examples = [
        ([1, 2, 2, 3, 4, 4, 3], True),
        ([1, 2, 2, None, 3, None, 3], False),
        ([1, 2, 2, 3, 4, 4, 3, 5, None, None, None, None, None, None, 6], False),
        ([1, 2, 2, 3, 4, 5, 3], False),
        ([1, 2], False),
        ([1], True),
        ([], True),
    ]

    for number, (tree, expected) in enumerate(examples, start=1):
        result = is_symmetric(tree)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Дерево {number}: {tree}")
        print(f"Результат {number}: {result} (ожидалось {expected}) {status}")
        print()
