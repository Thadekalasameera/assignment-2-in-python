#Group Words by Their First Character
def group_words(words):
    groups = {}

    for word in words:
        key = word[0].lower()

        if key in groups:
            groups[key].append(word)
        else:
            groups[key] = [word]

    result = {}

    for key in sorted(groups):
        groups[key].sort(key=lambda x: x.lower())
        result[key] = groups[key]

    return result


n = int(input())
words = input().split()

result = group_words(words)

for key in result:
    print(key + ":", *result[key])