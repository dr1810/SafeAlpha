import math
def maximum_average(prices, k):
    n = len(prices)

    if k <= 0 or k > n:
        return None

    left = 0
    right = left + k - 1

    initial_sum = 0

    for i in range(k):
        initial_sum += prices[i]

    max_average = initial_sum / k

    while right < n - 1:

        initial = prices[left]
        latest = prices[right + 1]

        initial_sum = initial_sum - initial + latest

        left += 1
        right += 1

        if initial_sum / k > max_average:
            max_average = initial_sum / k

        print(left, right, initial_sum, max_average)

    return max_average


prices = [12, 7, 15, 20, 8, 14, 25, 10]
k = 3

print(maximum_average(prices, k))
