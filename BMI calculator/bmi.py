def get_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Value must be positive. Try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_bmi(height, weight):
    return weight / (height ** 2)

height = get_float("Enter your height in meters: ")
weight = get_float("Enter your weight in kilograms: ")

# Calculate BMI
bmi = calculate_bmi(height, weight)

# Output
print(f"\nYour BMI is: {bmi:.2f}")

# Classification
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obesity"

print(f"Category: {category}")
