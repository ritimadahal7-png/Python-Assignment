
# 1. Create a file and write four records
file = open("farm_log.txt", "w")

file.write("2026-11-01,Tomato,Watering,2\n")
file.write("2026-11-01,Cauliflower,Weeding,3\n")
file.write("2026-11-02,Tomato,Fertilizer,1\n")
file.write("2026-11-03,Cauliflower,Harvest,4\n")

file.close()


# 2. Append today's work
file = open("farm_log.txt", "a")

file.write("2026-11-04,Tomato,Harvest,5\n")

file.close()


# 3. Read file line by line
crop_hours = {}
harvest_days = []

file = open("farm_log.txt", "r")

for line in file:
    date, crop, activity, hours = line.strip().split(",")

    hours = int(hours)

    # Calculate total hours for each crop
    if crop in crop_hours:
        crop_hours[crop] += hours
    else:
        crop_hours[crop] = hours

    # Store dates when harvesting happened
    if activity == "Harvest":
        harvest_days.append(date)

file.close()

print("Total hours for each crop:")
print(crop_hours)

print("Harvest days:")
print(harvest_days)


# 4. Count total entries using readlines()
file = open("farm_log.txt", "r")

lines = file.readlines()

print("Total entries:", len(lines))

file.close()
