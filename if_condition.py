# 4. If Condition

# 1 BMI
h = float(input("Enter height: "))
w = float(input("Enter weight: "))
bmi = w / (h*h)

if bmi >= 30:
    print("Obesity")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
else:
    print("Underweight")

# 2 City to Country
india = ["Mumbai", "Bangalore", "Chennai", "Delhi"]
uae = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]

city = input("Enter city: ")

if city in india:
    print("India")
elif city in uae:
    print("UAE")
elif city in australia:
    print("Australia")

# 3 Same country
c1 = input("City1: ")
c2 = input("City2: ")

def find_country(c):
    if c in india:
        return "India"
    if c in uae:
        return "UAE"
    if c in australia:
        return "Australia"

if find_country(c1) == find_country(c2):
    print("Same country")
else:
    print("Different countries")
