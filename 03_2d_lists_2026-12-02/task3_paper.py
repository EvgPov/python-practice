def paper(list_papers: list[int], bundles_papers: int)-> int:
    bundles_papers %= sum(list_papers)

    for i in range(len(list_papers)):
        if list_papers[i] > bundles_papers:
            return i
        bundles_papers -= list_papers[i]

    return 0


if __name__ == "__main__":
    examples = [
        ([5, 1, 5], 22, 0),
        ([3, 4, 1, 2], 25, 1),
    ]
    for input_list_papers, k, expected in examples:
        result = paper(input_list_papers, k)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Бумага по отделам: {input_list_papers}, пачек: {k} → отдел {result} (ожидалось {expected}) {status}")
