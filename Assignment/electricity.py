meters = {
    "H-101": [1200, 1265, 1340, 1520, 1590],
    "H-102": [880, 910, 945, 975, 1010],
    "H-103": [2300, 2420, 2470, 2530, 2700]
}

slabs = [
    (20, 4),
    (30, 7),
    (50, 9),
    (float("inf"), 11)
]

total_revenue = 0

for house, readings in meters.items():

    monthly_units = []

    for i in range(1, len(readings)):
        units = readings[i] - readings[i - 1]
        monthly_units.append(units)

    average = sum(monthly_units) / len(monthly_units)

    remaining = monthly_units[-1]
    bill = 0

    for limit, rate in slabs:

        if remaining <= 0:
            break

        units = min(remaining, limit)

        bill += units * rate
        remaining -= units

    total_revenue += bill

    print(house, "monthly units", monthly_units,
          "avg", round(average, 1),
          "latest bill Rs", bill)

print("Spikes (>50% jump):")

for house, readings in meters.items():

    units = []

    for i in range(1, len(readings)):
        units.append(readings[i] - readings[i - 1])

    for i in range(1, len(units)):

        if units[i] > units[i - 1] * 1.5:
            print(house, "month", i + 2,
                  ":", units[i - 1], "->", units[i])

print("Total latest-month revenue: Rs", total_revenue)