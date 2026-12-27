#Prime Number Checker Using Functions
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


n = int(input())

result = is_prime(n)

if result:
    print("Prime")
else:
    print("Not Prime")