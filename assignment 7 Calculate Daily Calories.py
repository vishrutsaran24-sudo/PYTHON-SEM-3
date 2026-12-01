# Assignment 7

def calculate_calories(carbs, fats, proteins):

    total = (carbs * 4) + (fats * 9) + (proteins * 4)

    return total


carbs = float(input("Enter Carbs in grams: "))
fats = float(input("Enter Fats in grams: "))
proteins = float(input("Enter Proteins in grams: "))

print()

result = calculate_calories(carbs, fats, proteins)

print("Total Calories =", result)
