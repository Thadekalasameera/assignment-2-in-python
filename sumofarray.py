#Find the Sum of Any Number of Arguments
def calculate_sum(*args):
    total = 0

    for num in args:
        total = total + num

    return total


numbers = list(map(int, input().split()))

result = calculate_sum(*numbers)

print(result)