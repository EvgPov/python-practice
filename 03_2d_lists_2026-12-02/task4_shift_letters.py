def shift_letter(letter: str, shift: int) -> str:
    return chr((ord(letter) - ord("a") + shift) % 26 + ord("a"))


def shift_letters(str_letters: str, nums: list[int]) -> str:
    shift: int = 0
    list_letters: list[str] = [""] * len(nums)

    for index in range(len(nums) - 1, -1, -1):
        shift = (shift + nums[index]) % 26
        list_letters[index] = shift_letter(str_letters[index], shift)

    return "".join(list_letters)


if __name__ == "__main__":
    examples = [
        ("abc", [3, 5, 9], "rpl"),
        ("z", [1], "a"),
        ("aaa", [1, 2, 3], "gfd"),
        ("xyz", [0, 0, 3], "abc"),
    ]
    for text, numbers, expected in examples:
        result = shift_letters(text, numbers)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Строка: {text!r}, сдвиги: {numbers} → {result!r} (ожидалось {expected!r}) {status}")
