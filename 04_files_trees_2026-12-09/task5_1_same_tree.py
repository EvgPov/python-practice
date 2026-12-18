def value(tree: list[int | None], i: int) -> int | None:
    return tree[i] if i < len(tree) else None


def trees_identical(tree_first: list[int | None], tree_second: list[int | None]) -> bool:
    def same(i: int) -> bool:
        a = value(tree_first, i)
        b = value(tree_second, i)

        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        if a != b:
            return False

        return same(2 * i + 1) and same(2 * i + 2)

    return same(0)


if __name__ == "__main__":
    examples = [
        ([1, 2], [1, 2, None], True),
        ([1, 2, 3], [1, 2, 3], True),
        ([1, 2, None], [1, None, 2], False),
        ([3, 2, 3], [3, 3, 2], False),
        ([], [], True),
        ([1], [], False),
        ([1, 2, 3, 4], [1, 2, 3, 5], False),
        ([1, 2, 3, 4], [1, 2, 3, 4, None, None], True),
    ]

    for number, (tree1, tree2, expected) in enumerate(examples, start=1):
        print(f"Пара деревьев №{number}: {tree1} - {tree2}")
        result = trees_identical(tree1, tree2)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Результат {number}: {result} (ожидалось {expected}) {status}")
        print()
