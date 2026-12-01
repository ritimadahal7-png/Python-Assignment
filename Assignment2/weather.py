temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2] 
rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0] 
avg_temp = sum(temps) / len(temps)
print("Average temperature:", avg_temp)

hottest = max(temps)
print("Hottest temperature:", hottest)


sorted_temps = sorted(temps)
print("Sorted:", sorted_temps)


last_3_days = temps[-3:]
print("Last 3 days:", last_3_days)

avg_rain = sum(rain) / len(rain)
print("Average rainfall:", avg_rain)


above_avg = [i + 1 for i in range(len(temps)) if temps[i] > avg_temp]

print("Days above average temperature:", above_avg)


heavy_rain = [i + 1 for i in range(len(rain)) if rain[i] >= 64.5]

print("Heavy rain days (>= 64.5 mm):", heavy_rain)
rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]

dry_days = 0

for rainfall in rain:
    if rainfall == 0:
        dry_days += 1

print("Dry days:", dry_days)
rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]

total_rain = sum(rain)

print("Total rainfall:", total_rain, "mm")

temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2, 23.0]
rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]

rain.append(80.5)

wettest = max(rain)

print("Wettest rainfall:", wettest, "mm")

wettest = max(rain)
print("After adding day 8:")