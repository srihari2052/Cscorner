
marks = {
    "math" : 90,
    "science" : 75
}
for k in marks.keys():
    print(k)
for v in marks.values():
    print(v)
for subject, score in marks.items():
    print(f"{subject},{score}")
