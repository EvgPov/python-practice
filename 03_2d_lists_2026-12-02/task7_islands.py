def islands(matrix: list[list[str]]) -> int:
    copy_matrix = [row[:] for row in matrix]
    n = len(copy_matrix )
    m = len(copy_matrix [0])
    islands_count: int = 0

    def sink(r: int, c: int) -> None:
        if  r < 0 or r >= n or c < 0 or c >= m or copy_matrix [r][c] != "1":
            return
        copy_matrix[r][c] = "0"
        sink(r - 1, c)
        sink(r + 1, c)
        sink(r, c - 1)
        sink(r, c + 1)

    for i in range(n):
        for j in range(m):
            if  copy_matrix [i][j] == "1":
                islands_count += 1
                sink(i, j)
    return islands_count


if __name__ == "__main__":
    examples = [
        ([["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"],
          ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]], 1),
        ([["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"],
          ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]], 3),
        ([["1", "0"], ["0", "1"]], 2),
        ([["1"], ["0"], ["1"]], 2),
        ([["0"]], 0),
        ([["1"]], 1),
    ]

    for input_matrix, expected in examples:
        print("Матрица:")
        for row in input_matrix:
            print(*row)

        before = [row[:] for row in input_matrix]
        result = islands(input_matrix)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Островов: {result} (ожидалось {expected}) {status}")
        print()


