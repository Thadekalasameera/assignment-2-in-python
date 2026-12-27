#Find the Most Frequent Element
def most_frequent(numbers):
    frequency = {}

    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    highest = 0
    result = None

    for num in frequency:
        if frequency[num] > highest:
            highest = frequency[num]
            result = num
        elif frequency[num] == highest and num < result:
            result = num

    return result


n = int(input())
numbers = list(map(int, input().split()))

result = most_frequent(numbers)
print(result)