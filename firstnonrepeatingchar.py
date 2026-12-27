def first_non_repeating(string):
    frequency = {}

    for ch in string:
        if ch in frequency:
            frequency[ch] += 1
        else:
            frequency[ch] = 1

    for ch in string:
        if frequency[ch] == 1:
            return ch

    return -1


string = input()
result = first_non_repeating(string)
print(result)