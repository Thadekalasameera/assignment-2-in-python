#Sort Numbers Based on Their Last Digit
def sort_numbers(numbers):
    result = sorted(numbers, key=lambda x: (abs(x) % 10, x))
    return result


n = int(input())
numbers = list(map(int, input().split()))

result = sort_numbers(numbers)
print(*result)