required = {"python", "sql", "excel", "statistics"}

applicants = [
    {"name": "Ram", "age": 24, "cgpa": 3.4,
     "skills": {"python", "excel", "html"}},

    {"name": "Sita", "age": 37, "cgpa": 3.8,
     "skills": {"python", "sql", "excel", "statistics"}},

    {"name": "Gita", "age": 26, "cgpa": 3.6,
     "skills": {"python", "sql", "statistics", "tableau"}},

    {"name": "Hari", "age": 29, "cgpa": 2.7,
     "skills": {"sql", "excel", "statistics", "python"}}
]

interview = []
extra_skills = set()

for person in applicants:

    name = person["name"]
    age = person["age"]
    cgpa = person["cgpa"]
    skills = person["skills"]

    if age < 21 or age > 35:
        print(name, "rejected (age", age, ")")
        continue

    matched = required.intersection(skills)
    missing = required.difference(skills)

    percentage = len(matched) / len(required) * 100

    extra_skills = extra_skills.union(skills.difference(required))

    if percentage >= 75 and cgpa >= 2.5:
        print(name, percentage, "% match, shortlisted")
        interview.append((percentage, cgpa, name))
    else:
        print(name, percentage, "% match, not shortlisted")

    print("Missing skills:", sorted(missing))

interview.sort(reverse=True)

print("Interview order:", [person[2] for person in interview])
print("Extra skills:", sorted(extra_skills))