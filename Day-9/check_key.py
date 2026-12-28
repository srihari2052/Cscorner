

def has_key(students,key):
    if key in students:
        return True
    else:
        return False
print(has_key({"name" : "harry" , "age" : 20},"name"))
print(has_key({"name" : "harry" , "age" : 20},"city"))

        
