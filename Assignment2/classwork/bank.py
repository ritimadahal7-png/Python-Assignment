# Land Area Converter

length = float(input("Enter length in feet: "))
breadth = float(input("Enter breadth in feet: "))

# Calculate area in square feet
area = length * breadth

# Convert square feet into ropani
ropani = area / 5476

# Convert square feet into aana
aana = area / 342.25

print("Area in Square Feet:", round(area, 2))
print("Area in Ropani:", round(ropani, 2))
print("Area in Aana:", round(aana, 2))