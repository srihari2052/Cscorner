
def second_number(numbers):
    max_n = numbers[0]
    second_n = numbers[0]
    for i in numbers:
        if i > max_n:
            second_n = max_n
            max_n = i
        elif i > second_n and i != max_n:
            second_n = i
    return second_n
print(second_number([10, 45, 7, 89, 23]))
