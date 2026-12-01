
# Exam Result with Grade System

subjects = ["Nepali", "English", "Maths", "Science", "Computer"]

total_points = 0
ng_count = 0

# Loop through each subject
for subject in subjects:

    marks = float(input(subject + " marks: "))

    # Find grade and grade point
    if marks >= 90:
        grade = "A+"
        point = 4.0

    elif marks >= 80:
        grade = "A"
        point = 3.6

    elif marks >= 70:
        grade = "B+"
        point = 3.2

    elif marks >= 60:
        grade = "B"
        point = 2.8

    elif marks >= 50:
        grade = "C+"
        point = 2.4

    elif marks >= 40:
        grade = "C"
        point = 2.0

    elif marks >= 35:
        grade = "D"
        point = 1.6

    else:
        grade = "NG"
        point = 0.0
        ng_count += 1

    # Add grade points
    total_points += point

    print(subject, "grade", grade, "point", point)

# Calculate GPA
gpa = total_points / len(subjects)

# Check final result
if ng_count > 0:
    print("Student is Not Graded")

else:
    print(f"GPA: {gpa:.2f}")

    if gpa >= 3.6:
        overall_grade = "A+"
    elif gpa >= 3.2:
        overall_grade = "A"
    elif gpa >= 2.8:
        overall_grade = "B+"
    elif gpa >= 2.4:
        overall_grade = "B"
    elif gpa >= 2.0:
        overall_grade = "C+"
    elif gpa >= 1.6:
        overall_grade = "C"
    else:
        overall_grade = "D"

    print("Overall grade:", overall_grade)
