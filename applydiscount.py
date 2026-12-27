#Apply Discount to Products
def apply_discount(products, discount):
    result = {}

    names = sorted(products)

    prices = list(map(
        lambda price: price - (price * discount / 100),
        [products[name] for name in names]
    ))

    for i in range(len(names)):
        result[names[i]] = prices[i]

    return result


n = int(input())
products = {}

for i in range(n):
    name, price = input().split()
    products[name] = float(price)

discount = float(input())

result = apply_discount(products, discount)

for name in result:
    print(name, "{:.2f}".format(result[name]))