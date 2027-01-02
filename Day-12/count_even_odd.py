

def count_even_odd(numbers):
    result = {}
    even_count = 0
    odd_count = 0
    for i in numbers:
        if i % 2 == 0:
            even_count = even_count + 1
        else:
            odd_count = odd_count + 1
    result["even"] = even_count
    result["odd"] = odd_count
    return result
            
print(count_even_odd([1, 2, 3, 4, 5, 6]))
    