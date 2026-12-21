
def vowels_check(string):
    count = 0
    for i in string:
        if string == "aeiouAEIOU":
            count = count + 1
    return count
print(vowels_check("HELLO"))