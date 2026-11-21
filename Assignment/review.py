reviews = [
    ("Momo Magic", 5,
     "Delicious momo and friendly staff, very clean place"),

    ("Momo Magic", 4,
     "Tasty food but slow service"),

    ("Thakali Kitchen", 2,
     "Food was cold and the place was dirty"),

    ("Thakali Kitchen", 3,
     "Good dal bhat but expensive and slow"),

    ("Lakeside Cafe", 5,
     "Amazing view, delicious coffee, friendly owner")
]

positive = {
    "delicious", "friendly", "clean",
    "tasty", "good", "amazing"
}

negative = {
    "slow", "cold", "dirty",
    "expensive", "rude"
}

ratings = {}
word_count = {}

for place, rating, review in reviews:

    words = review.lower().replace(",", "").split()

    positive_words = set(words).intersection(positive)
    negative_words = set(words).intersection(negative)

    if len(positive_words) > len(negative_words):
        mood = "Positive"

    elif len(positive_words) < len(negative_words):
        mood = "Negative"

    else:
        mood = "Mixed"

    print(place, "Positive:", len(positive_words),
          "Negative:", len(negative_words),
          "Mood:", mood)

    if place not in ratings:
        ratings[place] = []

    ratings[place].append(rating)

    for word in words:

        if word not in word_count:
            word_count[word] = 0

        word_count[word] += 1

print("\nAverage ratings:")

for place, values in ratings.items():

    average = sum(values) / len(values)

    print(place, round(average, 2))

sorted_words = sorted(
    word_count.items(),
    key=lambda x: (-x[1], x[0])
)

print("\nTop 3 opinion words:")

for word, count in sorted_words[:3]:
    print(word, count)