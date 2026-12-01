
# Import and Export Summary

# Given trade data
trade = [
    ("Carpet", "USA", "export", 12.5),
    ("Petroleum", "India", "import", 210.0),
    ("Tea", "India", "export", 8.2),
    ("Pashmina", "UK", "export", 6.1),
    ("Vehicles", "Japan", "import", 45.3),
    ("Cardamom", "India", "export", 9.7)
]

# Initialize variables
total_exports = 0
total_imports = 0
india_deals = 0

partners = set()

top_product = ""
top_value = 0

# Loop using tuple unpacking
for product, country, kind, value in trade:

    # Calculate exports
    if kind == "export":
        total_exports += value

        # Find top export product
        if value > top_value:
            top_value = value
            top_product = product

    # Calculate imports
    elif kind == "import":
        total_imports += value

    # Collect trading partners
    partners.add(country)

    # Count India deals
    if country == "India":
        india_deals += 1

# Calculate trade balance
trade_balance = total_exports - total_imports

# Print results
print(f"Exports: {total_exports} M USD, Imports: {total_imports} M USD")
print(f"Trade balance: {trade_balance} M USD")
print(f"Top export: {top_product} {top_value}")

print("Trading partners:", sorted(partners))

# First record and its product
print("First record:", trade[0], "-> product:", trade[0][0])

# India deals
print("Deals with India:", india_deals)

# Note: trade[0][3] = 15 will give a TypeError
# because tuples are immutable and cannot be changed.
