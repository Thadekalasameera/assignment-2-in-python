def sort_students(students):
    students.sort(key=lambda x: (-x[1], x[0]))
    return students
n = int(input())
students = []
for i in range(n):
    name = input()
    marks = int(input())
    students.append((name, marks))

result = sort_students(students)

for student in result:
    print(student[0], student[1])