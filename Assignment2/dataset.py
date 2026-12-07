
import csv

with open("student_performance.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print(header)

    pass_count = 0
    fail_count = 0
    above_90_count = 0

    for row in reader:
        student_id = row[0]
        marks = float(row[11])
        status = row[12]

        if status == "Pass":
            pass_count += 1
        else:
            fail_count += 1

        if marks > 90:
            above_90_count += 1

    print("Total Passed:", pass_count)
    print("Total Failed:", fail_count)
    print("Students scoring above 90:", above_90_count)

import csv

campus_count = {}

with open("student_performance.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)

    for row in reader:
        campus = row[1]

        if campus in campus_count:
            campus_count[campus] += 1
        else:
            campus_count[campus] = 1

print("Students appeared from each campus:")

for campus, count in campus_count.items():
    print(campus, ":", count)


