
def rev_s(string):
    reverse = ""
    for letters in string:
        reverse = letters + reverse
    return reverse
print(rev_s("harry"))