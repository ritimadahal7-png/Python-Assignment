import csv
with open("menu.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print("Header:", header)
    total = 0
    highest_price = 0
    expensive_item = ""
    for row in reader:
        price = row[1]
        print(row, "->", type(price).__name__,
              "converted to", int(price))
        price = int(price)
        total += price
        if price > highest_price:
            highest_price = price
            expensive_item = row[0]
    print("Total of all items: Rs", total)
    print("Most expensive:", expensive_item, highest_price)
