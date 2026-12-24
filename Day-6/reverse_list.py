

#fun
#mt list tostore 
#search every element
#insert the nmber



def reverse_list(numbers):
    reversed_list = []
    for i in numbers:
        reversed_list.insert(0,i)
    return reversed_list
print(reverse_list([1, 2, 3, 4]))