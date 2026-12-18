def value(tree: list[int | None], i: int) -> int | None:
    return tree[i] if i < len(tree) else None


def find_differences(
        tree_first: list[int | None], tree_second: list[int | None]
) -> list[tuple[int, int | None, int | None]]:
    length = max(len(tree_first), len(tree_second))
    non_identical_nodes = []

    for i in range(length):
        a = value(tree_first, i)
        b = value(tree_second, i)

        if a != b:
            non_identical_nodes.append((i, a, b))

    return non_identical_nodes


def format_differences(differences: list[tuple[int, int | None, int | None]]) -> str:
    if not differences:
        return "Деревья идентичны"
    return "\n".join(f"Узел {i}: {a} ≠ {b}" for i, a, b in differences)


if __name__ == "__main__":
    examples = [
        ([1, 2], [1, 2, None], []),
        ([1, 2, 3], [1, 2, 3], []),
        ([1, 2, None], [1, None, 2], [(1, 2, None), (2, None, 2)]),
        ([3, 2, 3], [3, 3, 2], [(1, 2, 3), (2, 3, 2)]),
        ([], [], []),
        ([1], [], [(0, 1, None)]),
        ([1, 2, 3, 4], [1, 2, 3, 5], [(3, 4, 5)]),
        ([1, 2, 3, 4], [1, 2, 3, 4, None, None], []),
    ]

    for number, (tree1, tree2, expected) in enumerate(examples, start=1):
        print(f"Пара деревьев №{number}: {tree1} - {tree2}")
        differences = find_differences(tree1, tree2)
        print(format_differences(differences))
        status = "OK" if differences == expected else "ОШИБКА"
        print(f"Результат {number}: {status}")
        print()
