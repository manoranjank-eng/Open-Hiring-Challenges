"""
NVIDIA / Domain 1 — Five beginner conditional and loop exercises.
Run: python five_python_exercises.py
Try the examples, then change the inputs to test edge cases.
"""

def exercise_1_even_or_odd():
    number = int(input("1) Enter an integer: "))
    print("Even" if number % 2 == 0 else "Odd")


def exercise_2_largest_of_three():
    a = float(input("2) First number: "))
    b = float(input("Second number: "))
    c = float(input("Third number: "))
    print("Largest:", max(a, b, c))


def exercise_3_factorial():
    number = int(input("3) Enter a non-negative integer: "))
    if number < 0:
        print("Factorial is not defined for negative integers.")
        return
    result = 1
    for value in range(2, number + 1):
        result *= value
    print("Factorial:", result)


def exercise_4_multiplication_table():
    number = int(input("4) Enter a number for its table: "))
    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")


def exercise_5_count_vowels():
    text = input("5) Enter a word or sentence: ")
    vowels = "aeiou"
    count = sum(1 for character in text.lower() if character in vowels)
    print("Vowel count:", count)


if __name__ == "__main__":
    exercise_1_even_or_odd()
    exercise_2_largest_of_three()
    exercise_3_factorial()
    exercise_4_multiplication_table()
    exercise_5_count_vowels()
