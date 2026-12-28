
def total_marks(marks):
    total = 0
    for v in marks.values():
        total = total + v
    return total
print(total_marks({"math" : 90 , "science" : 75, "english" :88}))