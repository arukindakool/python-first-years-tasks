
# Arunima Sudhir

# Initializing Variables
Weight = 0.0
Height = 0.0
Meters = 0.0
BMI = 0.0

# Input
Weight = int(input("Enter your weight in kilograms (kg):"))
Height = int(input("Enter your height in centimeters (cm):"))

# Processing
Meters = Height/100
BMI = Weight/Meters**2

# Output
print("BMI:" + str(BMI))                    
