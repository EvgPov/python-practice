def coin_change(list_coins: list[int], target_sum: int) -> int:
    dp = [float("inf")] * (target_sum + 1)
    dp[0] = 0

    for current_sum in range(1, target_sum + 1):
        for coin in list_coins:
            if coin <= current_sum:
                dp[current_sum] = min(dp[current_sum], dp[current_sum - coin] + 1)

    if dp[target_sum] == float("inf"):
        return -1
    return int(dp[target_sum])


if __name__ == "__main__":
    examples = [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1, 2, 5, 10], 0, 0),
    ]

    for coins, target_sum, expected in examples:
        result = coin_change(coins, target_sum)
        status = "OK" if result == expected else "ОШИБКА"
        print(f"Монеты: {coins}, сумма: {target_sum} → {result} (ожидалось {expected}) {status}")
