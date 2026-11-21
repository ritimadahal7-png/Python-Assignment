lakes = {
    "Tsho Rolpa": (20.0, 24.0,
                   [17.2, 17.5, 18.3, 19.0, 20.1, 22.0, 24.4, 25.0]),

    "Imja": (15.0, 18.0,
             [12.0, 12.1, 12.3, 12.2, 12.6, 13.0, 13.1, 13.3]),

    "Thulagi": (30.0, 33.0,
                [28.0, 28.9, 29.5, 30.2, 30.4, 30.1, 29.8, 29.6])
}

groups = {
    "Normal": [],
    "Watch": [],
    "Danger": []
}

for name, data in lakes.items():

    warning, danger, readings = data

    rises = []
    rapid_count = 0
    rapid_rise = False

    for i in range(1, len(readings)):

        rise = round(readings[i] - readings[i - 1], 2)
        rises.append(rise)

        if rise > 0.5:
            rapid_count += 1
        else:
            rapid_count = 0

        if rapid_count >= 3:
            rapid_rise = True

    status = "Normal"
    hour = 0

    for i, level in enumerate(readings):

        if level >= danger:
            status = "Danger"
            hour = i + 1
            break

        elif level >= warning and status == "Normal":
            status = "Watch"
            hour = i + 1

    groups[status].append(name)

    extra = ""

    if rapid_rise:
        extra = " + RAPID RISE"

    if status == "Normal":
        print(name, "max", max(readings),
              "m, biggest rise", max(rises),
              "m, status", status + extra)
    else:
        print(name, "max", max(readings),
              "m, biggest rise", max(rises),
              "m, status", status,
              "(from hour", hour, ")" + extra)

print(groups)

if len(groups["Danger"]) > 0:
    print("EVACUATE downstream of:",
          ", ".join(groups["Danger"]))