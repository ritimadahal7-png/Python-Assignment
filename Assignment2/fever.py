
# Fever and Dengue Screening

# Take input from user
temperature_f = float(input("Body temperature (F): "))
platelets = int(input("Platelet count: "))
days = int(input("Days of fever: "))
rash = input("Skin rash (y/n): ").lower()

# Convert Fahrenheit to Celsius
temperature_c = (temperature_f - 32) * 5 / 9

# Display temperature
print(f"Temperature: {temperature_c:.1f} C")

# Check health condition
if temperature_c >= 38 and platelets < 100000:
    print("HIGH risk: go to a hospital today")

elif temperature_c >= 38 and (days >= 3 or rash == "y"):
    print("MODERATE risk: get a blood test")

elif temperature_c >= 37.5:
    print("Mild fever: rest and drink fluids")

else:
    print("No fever")
