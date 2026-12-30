
#function 
# empth dict
# reverse the key and values


def invert_dict(data):
    reversed_dict = {}
    for key,values in data.items():
        reversed_dict[values] = key
    return reversed_dict
print(invert_dict({"a" : 1,"b" : 2}))

    