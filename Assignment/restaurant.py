menu = {
    1: ("Momo", 180),
    2: ("Chowmein", 150),
    3: ("Thakali Set", 450),
    4: ("Lassi", 120)
}

orders = ["1:2,4:2", "3:1,1:1,9:3", "2:3,1:2,4:1"]

items_sold = {}
invalid = []
total_collection = 0

for i in range(len(orders)):

    subtotal = 0

    parts = orders[i].split(",")

    for item in parts:

        code, quantity = item.split(":")
        code = int(code)
        quantity = int(quantity)

        if code not in menu:
            invalid.append(code)
            continue

        name, price = menu[code]

        subtotal += price * quantity

        if name not in items_sold:
            items_sold[name] = 0

        items_sold[name] += quantity

    service = subtotal * 0.10
    vat = (subtotal + service) * 0.13
    bill = subtotal + service + vat

    total_collection += bill

    print("Table", i + 1, ": subtotal Rs", subtotal,
          "bill Rs", round(bill, 2))

best_seller = max(items_sold, key=items_sold.get)

print("Items sold:", items_sold)
print("Best seller:", best_seller)
print("Invalid codes:", invalid)
print("Day's collection: Rs", round(total_collection, 2))