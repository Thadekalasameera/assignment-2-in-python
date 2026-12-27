#Filter Even Numbers Using Lambda
def find_even(numbers):
    result = list(filter(lambda x: x % 2 == 0, numbers))
    return result


n = int(input())
numbers = list(map(int, input().split()))

result = find_even(numbers)

if len(result) == 0:
    print("Empty")
else:
    print(*result)