
def high_num(numbers):          # list of number
    min_num = numbers[0]          # first nuber as max_num to comparre
    for i in numbers:              # search each and every number in list
        if i < min_num:            # 20>45 
            min_num = i
    return min_num
print(high_num([45, 12, 89, 7, 34, 2, 56]))
