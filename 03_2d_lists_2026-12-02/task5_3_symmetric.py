def is_symmetric(n: int, matrix: list[list[int]]) -> bool:
    if len(matrix) != n or not all(len(row) == n for row in matrix):
        raise ValueError("Матрица должна быть размером n × n")

    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True


if __name__ == "__main__":
    examples = [
        (3, [[0, 1, 2], [1, 5, 3], [2, 3, 4]], True),
        (3, [[0, 0, 0], [0, 0, 0], [1, 0, 0]], False),
    ]

    for len_matrix, input_matrix, expected in examples:
        print(f"Матрица: {input_matrix}")
        result = is_symmetric(len_matrix, input_matrix)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"  → {result} (ожидалось {expected}) {status}")

