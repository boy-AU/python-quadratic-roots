# Program to determine the nature of roots of a quadratic equation

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Check if it's a quadratic equation
if a == 0:
    print("This is not a quadratic equation.")
else:
    discriminant = b**2 - 4*a*c

    if discriminant > 0:
        print("The equation has two real and distinct roots.")
    elif discriminant == 0:
        print("The equation has two real and equal roots.")
    else:
        print("The equation has two complex (imaginary) roots.")
