def second_largest(arr):
    largest = arr[0]
    second = None
    for i in range(1, len(arr)):
        if arr[i] > largest:
            second = largest
            largest = arr[i]
        elif arr[i] < largest:
            if second == None or arr[i] > second:
                second = arr[i]
    if second == None:
        print(-1)
    else:
        print(second)
n = int(input())
arr = list(map(int, input().split()))
second_largest(arr)