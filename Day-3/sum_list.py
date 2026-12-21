
def sum_list(numbers):
    count = 0
    for i in numbers:
        count = i + count
    return count
print(sum_list(([1, 2, 3, 4, 5])))