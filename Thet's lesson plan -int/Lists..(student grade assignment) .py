grades = [[88, 92, 79], [92, 90, 93], [85, 87, 90], [91, 85, 82]]

average_grades = []

for student_grade in grades:
    total = 0
    count = 0

    for grade in student_grade:
        total += grade
        count += 1

    average = total / count
    average_grades.append(average)

average_grades.sort(reverse = True)

for grade in average_grades:
    print(round(grade,2))



    





