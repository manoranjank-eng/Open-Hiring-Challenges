"""
TCS CodeVita — Interactive input/output practice.
Run: python interactive_practice.py
"""

def main():
    print("TCS CodeVita — Python input/output practice")
    first = int(input("Enter first integer: "))
    second = int(input("Enter second integer: "))
    print("Sum:", first + second)
    print("Difference:", first - second)
    print("Product:", first * second)
    if second != 0:
        print("Integer quotient:", first // second)
    else:
        print("Integer quotient: not available (division by zero)")
    print("Even/odd:", "Even" if first % 2 == 0 else "Odd")


if __name__ == "__main__":
    main()
