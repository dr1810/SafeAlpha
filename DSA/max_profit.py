def max_profit(prices):
    left = 0
    profit = 0

    for right in range(1, len(prices)):
        if prices[right] < prices[left]:
            left = right
        else:
            profit = max(
                profit,
                prices[right] - prices[left]
            )

    return profit
test = [7, 1, 5, 3, 6, 4]
test_cases = [
    [],
    [100],
    [100, 90, 80, 70],
    [50, 50, 50],
    [10, 20, 30, 40]
]
print(max_profit(test))
for i in test_cases:
    print(max_profit(i))