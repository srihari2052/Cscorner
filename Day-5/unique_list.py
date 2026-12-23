
def unique_list(numbers):
    result = []
    for i in numbers:
        if i not in result:
            result.append(i)
    return result
print(unique_list([1, 2, 2, 3, 4, 4, 5]))