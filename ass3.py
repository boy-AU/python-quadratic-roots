# Program to print a multiplication table

num = int(input("Enter a number: "))

print(f"\nMultiplication Table of {num}")
for i in range(1, 13):
    print(f"{num} x {i} = {num * i}")
