def highest_marks(students):
    highest = max(students.values())

    result = []

    for name in students:
        if students[name] == highest:
            result.append(name)

    result.sort()

    return result


n = int(input())
students = {}

for i in range(n):
    name, marks = input().split()
    students[name] = int(marks)

result = highest_marks(students)

for name in result:
    print(name)