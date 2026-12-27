def rotate_list(arr, k):
    n = len(arr)
    k = k % n
    rotated = arr[n-k:] + arr[:n-k]
    return rotated
n = int(input())
arr = list(map(int, input().split()))
k = int(input())
result = rotate_list(arr, k)
print(*result)