def min_average(temperatures,k):
    left = 0
    n = len(temperatures)
    if k <= 0 or k > n:
        return None
    left = 0
    right = left+k

    initial_sum = 0
    for i in range(k):
        initial_sum += temperatures[i]

    min_average = initial_sum/k
    while right < n:
        initial = temperatures[left]
        latest = temperatures[right]

        initial_sum = initial_sum - initial + latest
        
        left += 1
        right += 1

        if initial_sum/k < min_average:
            min_average = initial_sum/k
    return min_average

temperatures = [18, 12, 9, 15, 8, 6, 20]
k = 3

print(min_average(temperatures,k))