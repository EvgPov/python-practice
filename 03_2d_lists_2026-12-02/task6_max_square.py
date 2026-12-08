def is_square_of_ones(matrix: list[list[str]], top: int, left: int, size: int) -> bool:
    if top + size > len(matrix) or left + size > len(matrix[0]):
        raise ValueError("Размер рассматриваемого квадрата превышает размер матрицы")

    for i in range(top, top + size):
        for j in range(left, left + size):
            if matrix[i][j] != '1':
                return False
    return True


def max_square(matrix: list[list[str]]) -> int:
    n = len(matrix)
    m = len(matrix[0])
    best = 0
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == '1':
                for size in range(best + 1, min(n - i, m - j) + 1):
                    if not is_square_of_ones(matrix, i, j, size):
                        break
                    best = size

    return best


if __name__ == "__main__":
    examples = [
        ([["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"],
          ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]], 2),
        ([["0", "1"], ["1", "0"]], 1),
        ([["0"]], 0),
    ]

    for input_matrix, expected in examples:
        print("Матрица:")
        for row in input_matrix:
            print(*row)

        result = max_square(input_matrix)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Сторона: {result} (ожидалось {expected}) {status}")

        print(f"Площадь: {result * result}")
        for _ in range(result):
            print(*["1"] * result)
        print()
