def average(student):
    total = 0
    for i in student:
        total += i["grade"]

    if len(student) > 0:
        return total / len(student)

    return 0