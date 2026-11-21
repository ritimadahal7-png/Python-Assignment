matches = [
    ("W", 10, 1, 5, "Layla"),
    ("W", 3, 2, 4, "Tigreal"),
    ("L", 2, 6, 3, "Layla"),
    ("W", 8, 0, 6, "Gusion"),
    ("W", 5, 2, 9, "Layla"),
    ("W", 1, 3, 12, "Tigreal"),
    ("L", 4, 5, 2, "Gusion"),
    ("W", 7, 2, 8, "Layla")
]

wins = 0
current_streak = 0
longest_streak = 0

hero_kda = {}

for result, kills, deaths, assists, hero in matches:

    if result == "W":
        wins += 1
        current_streak += 1
    else:
        current_streak = 0

    if current_streak > longest_streak:
        longest_streak = current_streak

    if deaths == 0:
        deaths = 1

    kda = (kills + assists) / deaths

    if hero not in hero_kda:
        hero_kda[hero] = []

    hero_kda[hero].append(kda)

win_rate = wins / len(matches) * 100

print("Win rate:", round(win_rate, 1), "%")
print("Longest win streak:", longest_streak)

for hero, values in hero_kda.items():

    average = sum(values) / len(values)

    print(hero, "games", len(values),
          "avg KDA", round(average, 2))

most_played = max(hero_kda, key=lambda h: len(hero_kda[h]))

print("Most played hero:", most_played)