

def factorial_n(a):
    count = 1
    for i in  range(1,a+1):
        count = i * count
    return count
print(factorial_n(5))
