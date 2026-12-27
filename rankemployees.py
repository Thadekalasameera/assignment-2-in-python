#Rank Employees Based on Salary
def rank_employees(employees):
    result = sorted(employees, key=lambda x: (-x[1], x[0]))
    return result


n = int(input())
employees = []

for i in range(n):
    name, salary = input().split()
    employees.append((name, int(salary)))

result = rank_employees(employees)

for name, salary in result:
    print(name, salary)