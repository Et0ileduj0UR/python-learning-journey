student = {
    "name" : input("name:"),
    "grade1" : float(input("first grade:")),
    "grade2" : float(input("second grade:")),
    "grade3" : float(input("third grade:"))
}
average = (student["grade1"] + student["grade2"] + student["grade3"]) / 3
print("student:", student["name"])
print("average:", round(average, 2))
