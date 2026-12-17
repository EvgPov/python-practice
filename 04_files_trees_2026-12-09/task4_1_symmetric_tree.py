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
