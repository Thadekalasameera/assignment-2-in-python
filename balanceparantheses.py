#Balanced Parentheses
def check_balanced(string):
    stack = []

    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for ch in string:
        if ch in "({[":
            stack.append(ch)

        elif ch in ")}]":
            if len(stack) == 0:
                return "Not Balanced"

            if stack[-1] == pairs[ch]:
                stack.pop()
            else:
                return "Not Balanced"

    if len(stack) == 0:
        return "Balanced"
    else:
        return "Not Balanced"


string = input()
result = check_balanced(string)
print(result)