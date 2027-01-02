

def group_by_lenght(words):
    grouped_words = {}
    for w in words:
        lenght = len(w)
        if lenght not in grouped_words:
            grouped_words[lenght] = [] 
        grouped_words[lenght].append(w)
    return grouped_words


print(group_by_lenght(["hi", "harry", "python", "ok", "code"]))
        


