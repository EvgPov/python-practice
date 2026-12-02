def diagonal(matrix: list[list[int]], diag: bool = True) -> None:
    for row in range(len(matrix)):
        if diag:
            print(matrix[row][row], end=" ")
        else:
            print(matrix[len(matrix) - 1 - row][row], end=" ")
    print()


if __name__ == "__main__":
    n = int(input("Размер матрицы: "))
    input_matrix = []
    for i in range(n):
        input_row = [int(x) for x in input(f"Строка {i + 1} (через пробел): ").split()]
        input_matrix.append(input_row)


    print()
    print("Главная диагональ:")
    diagonal(input_matrix)


    print()
    print("Побочная диагональ:")
    diagonal(input_matrix, diag=False)
