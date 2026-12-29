# Personal Information Calculator

print("===== PERSONAL INFORMATION CALCULATOR =====")

# Getting user information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))

# Calculations
age_next_year = age + 1
height_in_meters = height / 100
bmi = weight / (height_in_meters ** 2)

# Displaying information
print("\n===== YOUR PROFILE =====")

print("Name:", name)
print("Age:", age)
print("Age next year:", age_next_year)
print("Height:", height, "cm")
print("Weight:", weight, "kg")
print("BMI:", round(bmi, 2))

print("===== THANK YOU =====")