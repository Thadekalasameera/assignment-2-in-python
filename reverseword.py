#reverse word with out reversing character#
def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    result = " ".join(reversed_words)
    return result


sentence = input()
result = reverse_words(sentence)
print(result)