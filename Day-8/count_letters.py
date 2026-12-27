

def count_words(word):
    result = {}
    for i in word:
        if i in result:
            result[i] = result[i] + 1
        else:
            result[i] = 1
    return result
print(count_words("hello"))




