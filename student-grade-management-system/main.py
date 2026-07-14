total = 0
students = []
grades = []

def find_highest_grade(grade_list):
    count = len(grade_list)

    for result in grade_list:
        index = grade_list.index(result)
        last_index = count - 1
        greatest = True

        while last_index > 0:
            result1 = grade_list[last_index]
            index1 = grade_list.index(result1)

            if result1 > result and index != index1:
                greatest = False
                break

            last_index -= 1

        if greatest == False:
            continue
        elif greatest == True:
            break

    return result


def print_result(grade, grades, students, mode):
    count1 = len(grades)
    indexes = []
    grade_indexes = []

    count = 0
    while count < count1:
        grade_indexes.append(count)
        count += 1

    for index in grade_indexes:
        grade3 = grades[index]

        if grade3 == grade:
            indexes.append(index)

    count = len(indexes)

    if count == 1 and mode == "Best":
        print(f"The top student is {students[indexes[0]]} with a grade of {grade}")

    elif count > 1 and mode == "Best":
        students_text = ""

        if count > 2:
            while count > 2:
                students_text += f"{students[indexes[count - 1]]}, "
                count -= 1

        students_text += f"{students[indexes[1]]} and {students[indexes[0]]}"
        print(f"The top students are {students_text}, each with a grade of {grade}")

    elif count == 1 and mode == "Worst":
        print(f"The lowest-performing student is {students[indexes[0]]} with a grade of {grade}")

    elif count > 1 and mode == "Worst":
        students_text = ""

        if count > 2:
            while count > 2:
                students_text += f"{students[indexes[count - 1]]}, "
                count -= 1

        students_text += f"{students[indexes[1]]} and {students[indexes[0]]}"
        print(f"The lowest-performing students are {students_text}, each with a grade of {grade}")

while True:
    student = input("Enter a student's name (type 'end' to finish): ")

    if student == "end":
        break

    students.append(student)

    if student == "":
        is_number = False
        print("Enter a student's name or type 'end'!")
    else:
        try:
            grade = float(input("Enter the student's grade: "))
            is_number = True
        except ValueError:
            is_number = False
            print("The grade must be a number!")

    if is_number == True:
        if 0.9 < grade < 10.1:
            grades.append(grade)

        elif grade > 10:
            print("The grade cannot be greater than 10!")
            students.remove(student)

        elif grade < 1:
            print("The grade cannot be less than 1!")
            students.remove(student)

    elif is_number == False:
        students.remove(student)

    student_index = len(students) - 1
    student_indexes = []
    index = 0

    while index <= student_index:
        student_indexes.append(index)
        index += 1

    for index in student_indexes:
        student = students[index]
        grade = grades[index]
        print(f"{student}'s grade: {grade}")

original_grades = list(grades)

print()

count = len(students)
print(f"{count} student records have been entered")

last_index = count - 1

while last_index > -1:
    total += grades[last_index]
    last_index -= 1

average = total / count
print(f"The average grade is {round(average, 2)}")

mode = "Best"
for student in students:
    greatest = True
    last_index = count - 2
    index = students.index(student)
    grade = grades[index]
    grades.remove(grade)

    while last_index > -1:
        grade1 = grades[last_index]

        if grade1 > grade:
            greatest = False
            break

        last_index -= 1

    grades = list(original_grades)

    if greatest == False:
        continue

    break

print_result(grade, grades, students, mode)
mode = "Worst"

for student in students:
    smallest = True
    last_index = count - 2
    index1 = students.index(student)
    grade = grades[index1]
    grades.remove(grade)

    while last_index > -1:
        grade1 = grades[last_index]

        if grade1 < grade:
            smallest = False
            break

        last_index -= 1

    grades = list(original_grades)

    if smallest == False:
        continue

    break

print_result(grade, grades, students, mode)

grade_indexes = []
count = 0
count1 = len(grades)

while count < count1:
    grade_indexes.append(count)
    count += 1

for index in grade_indexes:
    grade = grades[index]

    if grade >= 8:
        student = students[index]
        print(f"{student} scored higher than 8, with a grade of {grade}")

sorted_grades = []
grade_list = list(original_grades)
grade_count = len(grade_list)
while grade_count > 2:
    highest_grade = 0
    highest_grade = find_highest_grade(grade_list)
    sorted_grades.append(highest_grade)
    grade_list.remove(highest_grade)
    grade_count -= 1

if len(students) > 1:
    if grade_list[0] > grade_list[1]:
        sorted_grades.append(grade_list[0])
        grade_list.remove(grade_list[0])

    elif grade_list[0] < grade_list[1]:
        sorted_grades.append(grade_list[1])
        grade_list.remove(grade_list[1])

    elif grade_list[0] == grade_list[1]:
        sorted_grades.append(grade_list[0])
        grade_list.remove(grade_list[0])

sorted_grades.append(grade_list[0])

print()
print("Students sorted by grade (highest to lowest):")

sorted_grades_index = len(sorted_grades) - 1
used_indexes = []
indexes = []
original_grades_index = len(original_grades) - 1
index1 = 0

while index1 <= original_grades_index:
    indexes.append(index1)
    index1 += 1

while sorted_grades_index > -1:

    if len(used_indexes) == 0:
        index = original_grades.index(sorted_grades[0])

    elif len(used_indexes) > 0:
        for index in indexes:
            already_used = False
            grade = original_grades[index]

            if grade != sorted_grades[0]:
                continue

            elif grade == sorted_grades[0]:
                for element in used_indexes:
                    if index != element:
                        continue
                    elif index == element:
                        already_used = True
                        break

            if already_used == False:
                break
            elif already_used == True:
                continue

    student = students[index]
    grade = original_grades[index]

    sorted_grades.remove(sorted_grades[0])
    sorted_grades_index -= 1
    used_indexes.append(index)

    print(f"   {student}: {grade:.2f}")
