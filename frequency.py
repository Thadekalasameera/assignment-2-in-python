def find_frequency(t, x):
    count = 0
    for i in t:
        if i == x:
            count = count + 1
    return count
n = int(input())
t = tuple(map(int, input().split()))
x = int(input())
result = find_frequency(t, x)
print(result)