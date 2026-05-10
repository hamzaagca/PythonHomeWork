def word_count(text):

    words = text.lower().split()

    counts = {}

    for word in words:

        if word in counts:
            counts[word] += 1

        else:
            counts[word] = 1

    return counts


def main():

    sentence = input("Enter a sentence: ")

    result = word_count(sentence)

    for key, value in result.items():
        print(key, ":", value)


main()