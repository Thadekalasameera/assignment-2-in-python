def common_elements(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    common = set1.intersection(set2)
    result = sorted(common)
    if len(result) == 0:
        return [-1]
    else:
        return result
n1 = int(input())
list1 = list(map(int, input().split()))
n2 = int(input())
list2 = list(map(int, input().split()))
result = common_elements(list1, list2)

print(*result)