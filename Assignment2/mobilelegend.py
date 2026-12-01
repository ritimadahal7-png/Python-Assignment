
# Mobile Legend Hero Statistics

# Given data
heroes = {
    "Layla":   {"role": "Marksman", "matches": 40, "wins": 26},
    "Tigreal": {"role": "Tank", "matches": 25, "wins": 12},
    "Gusion":  {"role": "Assassin", "matches": 32, "wins": 21},
    "Miya":    {"role": "Marksman", "matches": 18, "wins": 8},
}

# 1. Print hero role and win rate
best_hero = ""
best_rate = 0

for name, details in heroes.items():

    role = details["role"]
    matches = details["matches"]
    wins = details["wins"]

    win_rate = (wins / matches) * 100

    print(f"{name:8} {role:9} win rate {win_rate:.1f}%")

    # Find best hero
    if win_rate > best_rate:
        best_rate = win_rate
        best_hero = name

print(f"Best hero: {best_hero} ({best_rate:.1f}%)")


# 2. Layla wins one more match
heroes["Layla"]["matches"] += 1
heroes["Layla"]["wins"] += 1


# 3. Add a new hero: Franco
heroes["Franco"] = {
    "role": "Tank",
    "matches": 5,
    "wins": 3
}


# 4. Group heroes by role
role_groups = {}

for name, details in heroes.items():

    role = details["role"]

    role_groups.setdefault(role, []).append(name)


# Print heroes grouped by role
for role, names in role_groups.items():
    print(f"{role}: {names}")


# Print updated Layla details
print("Layla now:", heroes["Layla"])
