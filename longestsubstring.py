#Longest Substring Without Repeating Characters#
def longest_substring(string):
    seen = set()
    left = 0
    max_length = 0

    for right in range(len(string)):
        while string[right] in seen:
            seen.remove(string[left])
            left += 1

        seen.add(string[right])

        length = right - left + 1

        if length > max_length:
            max_length = length

    return max_length


string = input()
result = longest_substring(string)
print(result)