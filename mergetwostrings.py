def merge_dictionaries(dict1, dict2):
    result = {}
    for product in dict1:
        result[product] = dict1[product]
    for product in dict2:
        if product in result:
            result[product] = result[product] + dict2[product]
        else:
            result[product] = dict2[product]
    sorted_result = {}
    for product in sorted(result):
        sorted_result[product] = result[product]
    return sorted_result
n1 = int(input())
dict1 = {}
for i in range(n1):
    product, quantity = input().split()
    dict1[product] = int(quantity)
n2 = int(input())
dict2 = {}
for i in range(n2):
    product, quantity = input().split()
    dict2[product] = int(quantity)
result = merge_dictionaries(dict1, dict2)
for product in result:
    print(product, result[product])