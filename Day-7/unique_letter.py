

def unique_words(word):
    result = []
    for w in word:
        if w not in result:
            result.append(w)
    return"".join(result)
print(unique_words("banana"))