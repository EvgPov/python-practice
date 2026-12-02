def sum_three(list_numbers: list[int], target_value: int) -> list[list[int]]:
    sorted_list = sorted(list_numbers)
    result = []
    length_list = len(list_numbers)

    for index in range(length_list - 2):
        if index > 0 and sorted_list[index] == sorted_list[index - 1]:
            continue

        left = index + 1
        right = length_list - 1

        while left < right:
            total = sorted_list[index] +  sorted_list[left] +  sorted_list[right]

            if total == target_value:
                result.append([sorted_list[index],  sorted_list[left],  sorted_list[right]])
                left += 1
                right -= 1
                while left < right and  sorted_list[left] ==  sorted_list[left - 1]:
                    left += 1
                while left < right and  sorted_list[right] ==  sorted_list[right + 1]:
                    right -= 1
            elif total < target_value:
                left += 1
            else:
                right -= 1

    return result


def print_arrays(arrays: list[list[int]]) -> None:
    if not arrays:
        print([])
    for array in arrays:
        print(array)


if __name__ == "__main__":
    examples = [
        [-1, 0, 1, 2, -1, -4],
        [0, 1, 1],
        [0, 0, 0],
    ]
    for numbers in examples:
        print(f"Список: {numbers}, сумма: 0")
        print_arrays(sum_three(numbers, 0))
        print()
