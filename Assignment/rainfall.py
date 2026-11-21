rain = {
    "Kathmandu": [0, 12.5, 70.2, 118.0, 40.1, 0, 1.2],
    "Pokhara": [35.0, 88.4, 20.3, 95.0, 5.0, 0, 0],
    "Biratnagar": [0, 0, 2.0, 10.5, 66.0, 210.5, 130.0]
}

heavy_stations = set()
totals = {}

for station, values in rain.items():

    total = sum(values)
    rainy_days = 0
    consecutive = 0
    flood = False

    for value in values:

        if value > 0:
            rainy_days += 1

        if value >= 64.5:
            heavy_stations.add(station)
            consecutive += 1
        else:
            consecutive = 0

        if consecutive >= 2:
            flood = True

    peak = max(values)
    day = values.index(peak) + 1

    totals[station] = total

    if flood:
        status = "FLOOD WATCH"
    else:
        status = "normal"

    print(station, "total", total,
          "mm, rainy days", rainy_days,
          "peak", peak, "mm on day", day, status)

wettest = max(totals, key=totals.get)

print("Wettest station:", wettest)
print("Stations with heavy rain:", sorted(heavy_stations))