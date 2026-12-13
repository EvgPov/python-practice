from pathlib import Path

DATA_FILE = Path(__file__).parent / "data.txt"


def read_rows(path: Path) -> dict[int, list[int]]:
    data_dict = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            key, data_list = line.split(maxsplit=1)
            data_dict[int(key)] = list(map(int, data_list.split(",")))
    return data_dict


def median(numbers: list[int]) -> float:
    sorted_numbers = sorted(numbers)
    length_of_sorted_numbers = len(sorted_numbers)
    middle_index = length_of_sorted_numbers // 2

    if length_of_sorted_numbers % 2 != 0:
        return float(sorted_numbers[middle_index])

    return (sorted_numbers[middle_index] + sorted_numbers[middle_index - 1]) / 2


if __name__ == "__main__":
    rows = read_rows(DATA_FILE)
    print(f"Количество строк в файле: {len(rows)}")

    try:
        row_number = int(input("Введите номер строки: "))
    except ValueError:
        print("Нужно ввести цеое число")
    else:
        if row_number in rows:
            median_value = median(rows[row_number])
            print(f"Медианное значение в этой строке: {median_value}")
        else:
            print("Строки с таким номером нет")
