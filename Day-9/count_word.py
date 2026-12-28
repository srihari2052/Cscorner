

def count_words(sentences):
    result = {}
    words = sentences.split()
    for w in words:
        if w in  result:
            result[w] = result[w] + 1
        else:
            result[w] = 1
    return result
print(count_words(" iam learning python and happy"))
