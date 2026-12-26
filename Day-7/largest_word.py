
def longest_word(sentences):
    long = sentences[0]
    for w in sentences:
        if len(w) > len(long):
            long = w
    return long 
print(longest_word(["iam", "harry", "python", "ok"]))


