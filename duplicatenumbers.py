#Duplicate Elements in a List
def find_duplicates(numbers):
    frequency = {}

    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    result = []

    for num in frequency:
        if frequency[num] > 1:
            result.append(num)

    result.sort()

    if len(result) == 0:
        return [-1]

    return result


n = int(input())
numbers = list(map(int, input().split()))

result = find_duplicates(numbers)
print(*result)