"""
TCS CodeVita — Week 1 Python problem set.
Run: python python_problem_set.py
Five independent beginner problems with sample test cases.
"""

def sum_two_numbers(a, b):
    return a + b


def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"


def number_sign(number):
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"


def print_one_to_n(n):
    return list(range(1, n + 1))


def largest_of_three(a, b, c):
    return max(a, b, c)


def run_tests():
    tests = [
        ("sum", sum_two_numbers(12, 8), 20),
        ("even/odd", even_or_odd(7), "Odd"),
        ("sign", number_sign(-4), "Negative"),
        ("loop", print_one_to_n(5), [1, 2, 3, 4, 5]),
        ("largest", largest_of_three(4, 9, 2), 9),
    ]

    print("TCS CodeVita — Week 1 practice results")
    passed = 0
    for name, actual, expected in tests:
        success = actual == expected
        passed += int(success)
        print(f"{name}: {'PASS' if success else 'FAIL'} | output={actual}")
    print(f"\nTest cases passed: {passed}/{len(tests)}")
    print("These are starter test cases, not an official CodeVita score.")


if __name__ == "__main__":
    run_tests()
