def transpose(matrix: list[list[int]]) -> list[list[int]]:
    n = len(matrix)
    if not all(len(row) == n for row in matrix):
        raise ValueError("Матрица должна быть квадратной")

    copy_matrix = [row[:] for row in matrix]
    for i in range(n):
        for j in range(i + 1, n):
            copy_matrix[i][j], copy_matrix[j][i] = copy_matrix[j][i], copy_matrix[i][j]
    return copy_matrix


if __name__ == "__main__":
    examples = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 4, 7], [2, 5, 8], [3, 6, 9]]),
        ([[1, 2], [3, 4]], [[1, 3], [2, 4]]),
        ([[5]], [[5]]),
    ]

    for input_matrix, expected in examples:
        print(f"Матрица: {input_matrix}")
        result = transpose(input_matrix)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"  → {result} (ожидалось {expected}) {status}")
