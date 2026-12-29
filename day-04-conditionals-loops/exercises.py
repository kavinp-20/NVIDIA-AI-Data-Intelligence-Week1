# Day 4: Five beginner Python exercises

# Exercise 1: Even or odd
number = int(input("1) Enter an integer: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# Exercise 2: Positive, negative, or zero
number = int(input("\n2) Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# Exercise 3: Largest of three numbers
a = float(input("\n3) Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print("Largest:", largest)

# Exercise 4: Sum from 1 to N
n = int(input("\n4) Enter a positive integer N: "))
if n < 1:
    print("Please enter N greater than or equal to 1.")
else:
    total = 0
    for value in range(1, n + 1):
        total += value
    print("Sum from 1 to", n, "=", total)

# Exercise 5: Multiplication table
n = int(input("\n5) Enter a number for its multiplication table: "))
for value in range(1, 11):
    print(n, "x", value, "=", n * value)
