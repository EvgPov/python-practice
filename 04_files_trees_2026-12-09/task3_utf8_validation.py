from pathlib import Path


DATA_FILE = Path(__file__).parent / "codeUTF-8.txt"


def read_rows(path: Path) -> list[list[int]]:
    data = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            data.append(list(map(int, line.split())))
    return data


def number_of_bytes(byte: str) -> int:
    if byte.startswith("0"):
        return 1
    if byte.startswith("10"):
        return 0
    if byte.startswith("110"):
        return 2
    if byte.startswith("1110"):
        return 3
    if byte.startswith("11110"):
        return 4

    return 0


def is_utf8(row: list[int]) -> bool:
    i = 0
    while i < len(row):
        num = number_of_bytes(format(row[i], "08b"))
        if num == 0:
            return False

        if i + num > len(row):
            return False

        for j in range(i + 1, i + num):
            if not format(row[j], "08b").startswith("10"):
                return False

        i += num
    return True


if __name__ == "__main__":
    rows = read_rows(DATA_FILE)

    for row in rows:
        result = is_utf8(row)
        if result:
            print(f"Строка {row} может быть корректной записью в кодировке UTF-8.")
        else:
            print(f"Строка {row} не может быть корректной записью в кодировке UTF-8.")


