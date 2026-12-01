
import json

# Given district data
districts = [
    {"name": "Sunsari", "rain_mm": 145, "temp_c": 31, "humidity": 85},
    {"name": "Dang", "rain_mm": 10, "temp_c": 36, "humidity": 22},
    {"name": "Kaski", "rain_mm": "NA", "temp_c": 24, "humidity": 70},
    {"name": "Jumla", "rain_mm": 5, "temp_c": 12},
    {"name": "Chitwan", "rain_mm": 70, "temp_c": 33, "humidity": 28}
]


# 1. Save data into districts.json
with open("districts.json", "w") as file:
    json.dump(districts, file, indent=4)


# 2. Load data with exception handling
try:
    with open("districts.json", "r") as file:
        data = json.load(file)

except FileNotFoundError:
    print("Error: districts.json file not found")

except json.JSONDecodeError:
    print("Error: Invalid JSON format")

else:
    risk_summary = []

    # 3. Process each district
    for district in data:

        try:
            name = district["name"]
            rain = float(district["rain_mm"])
            temp = float(district["temp_c"])
            humidity = float(district["humidity"])

            # Calculate flood risk
            if rain >= 100:
                flood_risk = "High"
            elif rain >= 50:
                flood_risk = "Medium"
            else:
                flood_risk = "Low"

            # Calculate fire risk
            if temp > 30 and humidity < 30:
                fire_risk = "High"
            else:
                fire_risk = "Low"

            # Store results
            result = {
                "district": name,
                "flood_risk": flood_risk,
                "fire_risk": fire_risk
            }

            risk_summary.append(result)

        except ValueError:
            print(
                f"Skipped {district['name']}: "
                f"rain value '{district['rain_mm']}' is not a number"
            )

        except KeyError as error:
            print(
                f"Skipped {district['name']}: "
                f"missing {error}"
            )

    # 4. Save results to risk_summary.json
    with open("risk_summary.json", "w") as file:
        json.dump(risk_summary, file, indent=4)

    # Print results
    for result in risk_summary:
        print(result)

    print("Saved", len(risk_summary), "districts to risk_summary.json")
