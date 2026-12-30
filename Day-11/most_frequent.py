
#fun
#most frequent word to print
# check all list



def most_frequent(words):
    counts = {}
    for w in words:
        if w in counts:
            counts[w] = counts[w] + 1
        else:
            counts[w] = 1
    max_word = words[0]
    max_count = 0
    for w ,count in counts.items():
        if count  > max_count:
            max_count = count
            max_word = w
    return max_word 
print(most_frequent(["apple", " banana" , "kiwi" , "apple" ,"mango" ,"apple"]))                # 
