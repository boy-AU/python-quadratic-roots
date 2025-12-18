import math

# Input coefficients
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Check if it's a quadratic equation
if a == 0:
    print("This is not a quadratic equation.")
else:
    # Calculate the discriminant
    d = b**2 - 4*a*c

    if d > 0:
        root1 = (-b + math.sqrt(d)) / (2*a)
        root2 = (-b - math.sqrt(d)) / (2*a)
        print("Two real and distinct roots:")
        print("Root 1 =", root1)
        print("Root 2 =", root2)

    elif d == 0:
        root = -b / (2*a)
        print("Two real and equal roots:")
        print("Root =", root)

    else:
        real_part = -b / (2*a)
        imaginary_part = math.sqrt(-d) / (2*a)
        print("Two complex roots:")
        print(f"Root 1 = {real_part} + {imaginary_part}i")
        print(f"Root 2 = {real_part} - {imaginary_part}i")
