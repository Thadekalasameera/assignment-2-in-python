def unique_elements(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    result = set1.symmetric_difference(set2)
    return sorted(result)
n1 = int(input())
list1 = list(map(int, input().split()))
n2 = int(input())
list2 = list(map(int, input().split()))
result = unique_elements(list1, list2)
if len(result) == 0:
    print("Empty")
else:
    print(*result)