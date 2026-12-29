"""
NVIDIA / Domain 1 — Python fundamentals starter.
Run: python python_fundamentals.py
Complete the TODOs, run the program, and capture your own terminal output.
"""

# 1. Variables, data types, operators
student_name = input("Enter your name: ")
age_text = input("Enter your age: ")
age = int(age_text)

print("\nHello,", student_name)
print("Age next year:", age + 1)
print("Name type:", type(student_name).__name__)
print("Age type:", type(age).__name__)

# 2. Simple condition
if age >= 18:
    print("Age category: adult")
else:
    print("Age category: under 18")

# 3. Loop
print("\nNumbers from 1 to 5:")
for number in range(1, 6):
    print(number)

# 4. Small data-literacy example
scores = [72, 85, 91, 68, 79]
print("\nSample scores:", scores)
print("Count:", len(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Mean:", sum(scores) / len(scores))

# 5. TODO: Try changing the sample values and explain how the mean changes.
