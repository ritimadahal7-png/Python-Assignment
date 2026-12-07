import csv
def get_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B+"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C+"
    elif mark >= 40:
        return "C"
    elif mark >= 35:
        return "D"
    else:
        return "NG"
with open("marks.csv", "r", newline="") as file:
    reader = csv.DictReader(file)  
    passed = 0
    total_students = 0
    for row in reader:
        name = row["name"]
        python = int(row["python"])
        stats = int(row["stats"])
        english = int(row["english"])
        marks = [python, stats, english]
        grades = [
            get_grade(python),
            get_grade(stats),
            get_grade(english)
        ]

        if "NG" in grades:
            result = "Not Graded"
        else:
            result = "Pass"
            passed += 1

        total_students += 1

        print(name, marks, grades, result)

    print("Students passed:", passed, "of", total_students)
