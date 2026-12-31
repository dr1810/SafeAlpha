def range_profits(profits, queries):
    n = len(profits)
    prefix_sum = [0]*(n+1)
    left = 0
    right = n
    while left < right:
        prefix_sum[left+1] = profits[left] + prefix_sum[left]
        left += 1

    answers = []
    for l,r in queries:
        answers.append(prefix_sum[r+1] - prefix_sum[l])
    return answers



profits = [5, -2, 8, 4, -3, 10]

queries = [(1, 4), (2, 5), (0, 3), (0, 5)]

print(range_profits(profits, queries))