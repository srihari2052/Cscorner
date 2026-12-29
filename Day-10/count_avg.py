
def count_avg(numbers):
    total = 0
    avg_n = 0
    for i in numbers:
        total = total + i
    average = total / len(numbers)
    for i in numbers:
        if i > average:
            avg_n = avg_n + 1
    return avg_n
print(count_avg([10, 20, 30, 40]))
