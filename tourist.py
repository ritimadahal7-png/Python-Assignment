tourist = []

for i in range(3):
    print("Enter tourist details")

    name = input("Enter name: ")
    country = input("Enter country: ")
    arrival_date = input("Enter arrival date: ")

    tourist.append([name, country, arrival_date])

print("\nAll Tourist Details:")

for t in tourist:
    print(t)
