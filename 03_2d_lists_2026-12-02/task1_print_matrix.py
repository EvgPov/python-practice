def print_matrix(rows: int, columns: int, str_values: str) -> None:
    numbers = str_values.split()
    for i in range(rows):
        row = numbers[i * columns:(i + 1) * columns]
        print(*row)

if __name__ == "__main__":
    number_rows = int(input("Количество строк: "))
    number_cols = int(input("Количество столбцов: "))
    line = input("Числа через пробел: ")
    print_matrix(number_rows, number_cols, line)
