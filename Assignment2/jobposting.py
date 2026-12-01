
# Job Posting Parser

# Given data
postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    "  web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL"
]

my_skills = {"python", "sql", "html"}

jobs = []

# 1. Process each job posting
for posting in postings:

    parts = posting.split("|")

    title = parts[0].strip().title()
    city = parts[1].strip().title()
    salary = int(parts[2].strip())

    # Fix ML Engineer capitalization
    title = title.replace("Ml", "ML")

    skills = [skill.strip().lower() for skill in parts[3].split(",")]

    # Store job as dictionary
    job = {
        "title": title,
        "city": city,
        "salary": salary,
        "skills": skills
    }

    jobs.append(job)


# 2. Print job details
for job in jobs:

    # Count matching skills
    matching_skills = len(set(job["skills"]) & my_skills)

    total_skills = len(job["skills"])

    print(f"{job['title']:15} {job['city']:10} NPR {job['salary']:,}  match {matching_skills}/{total_skills}")


# 3. Find jobs needing Python
python_jobs = []

for job in jobs:
    if "python" in job["skills"]:
        python_jobs.append(job["title"])

print("Jobs needing Python:", python_jobs)


# 4. Find highest salary job
highest_job = max(jobs, key=lambda job: job["salary"])

print("Highest salary:", highest_job["title"])


# 5. First title in capitals
first_title = jobs[0]["title"]

print("Title in capitals:", first_title.upper(),
      "| letters:", len(first_title.replace(" ", "")))
