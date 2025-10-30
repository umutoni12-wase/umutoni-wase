# Ask the user to input two numbers
a = int(input("Enter the first number (a): "))
b = int(input("Enter the second number (b): "))

# Swap without using a third variable
a = a + b
b = a - b
a = a - b

# Print the swapped values
print(f"After swapping: a = {a}, b = {b}")
