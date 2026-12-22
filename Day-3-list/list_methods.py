
numbers = [10,20,30,40,50]
numbers.append(60)
print("after append : ",numbers)

numbers.insert(1,15)
print("after insert :",numbers)

numbers.remove(30)
print("after remove :",numbers)

popped = numbers.pop()
print("popped :",popped)
print("after popped :",numbers)

numbers.extend([70,80])
print("after extending :",numbers)

index = numbers.index(10)
print("indexing :",index)
print("after indexing :",numbers)

count = (numbers.count(20))
print("count :",count)
print("after  counting :",numbers)

reverse = numbers.reverse()
print("reverse :",reverse)
print("after reversing :",numbers)

slicing = print(numbers[1:5])
print("after slicing :",slicing)
print("after slicing :",numbers)
