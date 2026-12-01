
import csv

# 1. Create roads.csv using csv.writer
with open("roads.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Write column headings
    writer.writerow([
        "project", "district", "length_km",
        "budget_crore", "spent_crore", "progress"
    ])

    # Write project data
    writer.writerow(["Mid-Hill Link", "Kaski", 42, 120, 96, 85])
    writer.writerow(["Valley Ring Road", "Kathmandu", 27, 300, 210, 60])
    writer.writerow(["Terai Feeder", "Bara", 18, 40, 44, 100])
    writer.writerow(["Mountain Access", "Solukhumbu", 35, 150, 30, 15])


# 2. Read roads.csv using csv.DictReader
projects = []

with open("roads.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:

        # Convert strings into numbers
        length = float(row["length_km"])
        budget = float(row["budget_crore"])
        spent = float(row["spent_crore"])
        progress = int(row["progress"])

        # 3. Calculate cost per km
        cost_per_km = budget / length

        # Find project status
        if progress == 100:
            status = "Completed"
        elif progress >= 50:
            status = "On track"
        else:
            status = "Delayed"

        # Check whether spending is over budget
        if spent > budget:
            over_budget = "YES"
        else:
            over_budget = "no"

        # Store calculated results
        projects.append({
            "project": row["project"],
            "district": row["district"],
            "cost_per_km": round(cost_per_km, 2),
            "status": status,
            "over_budget": over_budget
        })


# Display the report
for project in projects:
    print(
        f"{project['project']:18} "
        f"{project['cost_per_km']:.2f} crore/km  "
        f"{project['status']:10} "
        f"over budget: {project['over_budget']}"
    )


# 4. Save results to a new CSV file
with open("roads_report.csv", "w", newline="") as file:
    fieldnames = [
        "project", "district", "cost_per_km",
        "status", "over_budget"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(projects)

print("Saved roads_report.csv with", len(projects), "projects")
