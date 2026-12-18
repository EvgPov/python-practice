def value(tree: list[int | None], i: int) -> int | None:
    return tree[i] if i < len(tree) else None

def find_mismatch(tree: list[int | None]) -> tuple[int, int] | None:
    def check(i: int, j: int) -> tuple[int, int] | None:
        a = value(tree, i)
        b = value(tree, j)

        if a is None and b is None:
            return None
        if (a is None or b is None) or (a != b):
            return i, j

        outer = check(2 * i + 1, 2 * j + 2)
        if outer is not None:
            return outer

        return check(2 * i + 2, 2 * j + 1)

    return check(1, 2)


def print_tree(tree: list[int | None]) -> None:
    tree_length = len(tree)
    number_of_levels = tree_length.bit_length()
    string_tree = ["." if value is None else str(value) for value in tree]

    for i in range(number_of_levels):
        left_margin_spaces = 2**(number_of_levels - 1 - i) - 1
        between_elements_spaces = 2**(number_of_levels - i) - 1

        level_line = (" " * left_margin_spaces
                    + (" " * between_elements_spaces).join(string_tree[2 ** i - 1 : 2 ** (i + 1) - 1]))
        print(level_line)


def check_and_print(tree: list[int | None]) -> bool:
    mismatched = find_mismatch(tree)
    if mismatched is not None:
        i, j = mismatched
        print_tree(tree)
        print(f"Данные расходятся в узлах: {i} и {j} "
              f"(несовпадающие значения {value(tree, i)}, {value(tree, j)})")
        print()
        return False
    return True


if __name__ == "__main__":
    examples = [
        ([1, 2, 2, 3, 4, 4, 3], True),
        ([1, 2, 2, None, 3, None, 3], False),
        ([1, 2, 2, 3, 4, 4, 3, 9, 6, 7, 8, 8, 7, 6, 5], False),
        ([1, 2], False),
        ([1], True),
        ([], True),
    ]

    for number, (tree, expected) in enumerate(examples, start=1):
        print(f"Дерево {number}: {tree}")
        result = check_and_print(tree)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Результат {number}: {result} (ожидалось {expected}) {status}")
        print()
