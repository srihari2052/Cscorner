
def count_n(numbers):
    count = 0
    for i in numbers:
        if i > 0:
            count = count + 1
    return count 
print(count_n([-2, 5, 0, 8, -1, 3]))
