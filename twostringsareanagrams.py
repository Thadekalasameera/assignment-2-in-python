def check_anagram(str1, str2):
    str1 = str1.lower().replace(" ", "")
    str2 = str2.lower().replace(" ", "")

    if sorted(str1) == sorted(str2):
        return "Anagram"
    else:
        return "Not Anagram"


str1 = input()
str2 = input()

result = check_anagram(str1, str2)
print(result)