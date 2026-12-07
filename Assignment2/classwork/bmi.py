weight = float(input("Weight (kg): "))
height_cm = float(input("Height (cm): "))

height = height_cm / 100

bmi = weight / (height ** 2)

print("Height in metres:", height)
print("BMI:", round(bmi, 1))