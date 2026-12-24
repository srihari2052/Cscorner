
def sum_even_list(numbers):
    total = 0
    for i in numbers:
        if i % 2 == 0:
            total = total + i
    return total 
print(sum_even_list([1, 2, 3, 4, 5, 6]))