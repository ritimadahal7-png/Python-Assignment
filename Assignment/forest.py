districts = [
    ("Chitwan", "Bagmati", 36, 18, 25, 40),
    ("Kaski", "Gandaki", 27, 55, 10, 5),
    ("Dang", "Lumbini", 33, 30, 35, 20),
    ("Bardiya", "Lumbini", 38, 15, 32, 35),
    ("Ilam", "Koshi", 24, 70, 8, 3),
    ("Makwanpur", "Bagmati", 31, 40, 18, 12)
]

risk_groups = {
    "Low": [],
    "Moderate": [],
    "High": [],
    "Extreme": []
}

alert_provinces = set()

for name, province, temp, humidity, wind, days in districts:

    score = 0

    if temp > 35:
        score += 3
    elif temp > 30:
        score += 2
    elif temp > 25:
        score += 1

    if humidity < 20:
        score += 3
    elif humidity < 35:
        score += 2
    elif humidity < 50:
        score += 1

    if wind > 30:
        score += 2
    elif wind > 15:
        score += 1

    if days > 30:
        score += 3
    elif days > 14:
        score += 2
    elif days > 7:
        score += 1

    if score <= 3:
        risk = "Low"
    elif score <= 6:
        risk = "Moderate"
    elif score <= 8:
        risk = "High"
    else:
        risk = "Extreme"

    risk_groups[risk].append((name, score))

    if risk == "High" or risk == "Extreme":
        alert_provinces.add(province)

for risk, values in risk_groups.items():
    print(risk, ":", values)

print("Provinces to alert:", sorted(alert_provinces))