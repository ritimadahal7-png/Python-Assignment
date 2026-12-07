
# Job Posting Parser

postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    "  web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL"
]

my_skills = {"python", "sql", "html"}

jobs = []

for posting in postings:

    parts = posting.split("|")

    title = parts[0].strip().title()
    city = parts[1].strip().title()
    salary = int(parts[2].strip())

    title = title.replace("Ml", "ML")

    skills = [skill.strip().lower() for skill in parts[3].split(",")]


    job = {
        "title": title,
        "city": city,
        "salary": salary,
        "skills": skills
    }

    jobs.append(job)

for job in jobs:


    matching_skills = len(set(job["skills"]) & my_skills)

    total_skills = len(job["skills"])

    print(f"{job['title']:15} {job['city']:10} NPR {job['salary']:,}  match {matching_skills}/{total_skills}")


python_jobs = []

for job in jobs:
    if "python" in job["skills"]:
        python_jobs.append(job["title"])

print("Jobs needing Python:", python_jobs)

highest_job = max(jobs, key=lambda job: job["salary"])

print("Highest salary:", highest_job["title"])

first_title = jobs[0]["title"]

print("Title in capitals:", first_title.upper(),
      "| letters:", len(first_title.replace(" ", "")))
