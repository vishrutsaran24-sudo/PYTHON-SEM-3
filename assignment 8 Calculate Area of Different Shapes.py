# Assignment 8

def calculate_area(shape, a, b=0):

    if shape == "circle":
        area = 3.14 * a * a

    elif shape == "rectangle":
        area = a * b

    elif shape == "triangle":
        area = 0.5 * a * b

    else:
        print("Invalid Shape")
        return

    print("Area =", area)


print("1. Circle")
print("2. Rectangle")
print("3. Triangle")

choice = int(input("Enter Your Choice: "))

if choice == 1:

    radius = float(input("Enter Radius: "))
    calculate_area("circle", radius)

elif choice == 2:

    length = float(input("Enter Length: "))
    breadth = float(input("Enter Breadth: "))
    calculate_area("rectangle", length, breadth)

elif choice == 3:

    base = float(input("Enter Base: "))
    height = float(input("Enter Height: "))
    calculate_area("triangle", base, height)

else:
    print("Invalid Choice")
