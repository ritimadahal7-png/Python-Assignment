import csv

alert_count = 0
with open("rainfall.csv", "r", newline="") as infile, \
     open("rain_alerts.csv", "w", newline="") as outfile:

    reader = csv.DictReader(infile)
    fields = reader.fieldnames + ["alert"]

    writer = csv.DictWriter(outfile, fieldnames=fields)

    writer.writeheader()

    for row in reader:

        rain = float(row["rain_mm"])
        if rain >= 100:
            alert = "RED"

        elif rain >= 64.5:
            alert = "ORANGE"

        else:
            continue
        row["alert"] = alert
        writer.writerow(row)

        alert_count += 1
with open("rain_alerts.csv", "r", newline="") as file:
    print(file.read())

print("Districts with an alert:", alert_count)
