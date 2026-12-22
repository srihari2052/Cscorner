
def sum_square(a):
    total = 1
    count = 0
    for i in range(1,a+1):  # 1,2,3
        total = i * i   
        count = total + count    # 1 * 1 = 1 , total = 1// 2*2 = 4 total = 5//3*3 = 9+5 = 14
    return count
print(sum_square(10))
