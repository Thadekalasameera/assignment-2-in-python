#Student Details Using Keyword Arguments
def student_details(**kwargs):
    result = []

    for key in sorted(kwargs):
        result.append(key + ": " + str(kwargs[key]))

    return result


details = {}

n = int(input())

for i in range(n):
    key, value = input().split("=")
    details[key] = value

result = student_details(**details)

for item in result:
    print(item)