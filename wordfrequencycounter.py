def word_frequency(sentence):
    words = sentence.lower().split()

    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    result = sorted(frequency.items())

    return result


sentence = input()

result = word_frequency(sentence)

for word, count in result:
    print(word, count)