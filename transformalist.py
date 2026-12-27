#Transform a List Using Lambda and Map
def square_numbers(numbers):
    result = list(map(lambda x: x * x, numbers))
    return result


n = int(input())
numbers = list(map(int, input().split()))

result = square_numbers(numbers)
print(*result)