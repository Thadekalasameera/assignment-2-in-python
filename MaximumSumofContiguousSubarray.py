def max_subarray(arr):
    current_sum = arr[0]
    max_sum = arr[0]
    for i in range(1, len(arr)):
        current_sum = max(arr[i], current_sum + arr[i])
        if current_sum > max_sum:
            max_sum = current_sum
    return max_sum
n = int(input())
arr = list(map(int, input().split()))
result = max_subarray(arr)
print(result)