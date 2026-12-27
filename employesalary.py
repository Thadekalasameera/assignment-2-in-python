#calculate Employee Salary Using Different Arguments
def calculate_salary(basic, hra=None, da=None, bonus=0):
    if hra is None:
        hra = basic * 0.10

    if da is None:
        da = basic * 0.05

    total = basic + hra + da + bonus

    return total


basic = int(input())
hra = int(input())
da = int(input())
bonus = int(input())

result = calculate_salary(basic, hra, da, bonus)
print(int(result))