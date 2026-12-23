
def max_min_list(numbers):
    max_number = numbers[0]
    min_number = numbers[0]
    for i in numbers:
        if i > max_number:
            max_number = i
        if i < min_number:
            min_number = i
    return max_number,min_number
print(max_min_list([12, 45, 7, 88, 23, 8]))
           
