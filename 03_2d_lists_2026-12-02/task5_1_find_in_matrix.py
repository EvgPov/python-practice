def find_in_matrix(matrix: list[list[int]], number: int) -> tuple[int, list[list[int]]]:
    list_index: list[list[int]] = []
    for row in range(len(matrix)):
        for col in range(len(matrix[row])):
            if matrix[row][col] == number:
                list_index.append([row, col])
    return len(list_index), list_index


if __name__ == "__main__":
    examples = [
        ([[5, 7], [3, 7]], 7, 2, [[0, 1], [1, 1]]),
        ([[5, 7], [3, 7]], 10, 0, []),
        ([[1, 2, 1], [0, 1, 0], [1, 2, 1]], 1, 5, [[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]),
    ]

    for matrix, number, expected_count, expected_indexes in examples:
        count, indexes = find_in_matrix(matrix, number)
        ok = count == expected_count and indexes == expected_indexes
        status = "OK" if ok else "ОШИБКА"
        print(f"Матрица: {matrix}, число: {number}")
        print(f"  → {count}, {indexes} (ожидалось {expected_count}, {expected_indexes}) {status}")
