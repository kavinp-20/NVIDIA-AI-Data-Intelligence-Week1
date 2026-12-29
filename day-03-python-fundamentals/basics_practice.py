# Day 3: Python fundamentals practice

name = input("Enter your name: ")
age_text = input("Enter your age: ")
age = int(age_text)

height_text = input("Enter your height in metres (example 1.65): ")
height = float(height_text)

is_learning_python = True

print("\n--- Student details ---")
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Learning Python:", is_learning_python)

print("\n--- Data types ---")
print("name:", type(name))
print("age:", type(age))
print("height:", type(height))
print("is_learning_python:", type(is_learning_python))

# Simple arithmetic example
mark1 = float(input("\nEnter first mark: "))
mark2 = float(input("Enter second mark: "))
average = (mark1 + mark2) / 2
print("Average mark:", average)
