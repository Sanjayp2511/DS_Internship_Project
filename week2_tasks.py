"""
WEEK 2: DATA STRUCTURES AND FUNCTIONS
--------------------------------------------
Topics covered: lists, tuples, dictionaries, sets, functions,
lambda functions, recursion, list comprehension.

This file contains:
1. Hands-On Task 1 - Data structure operations & transformations
2. Hands-On Task 2 - Sum of squares & filtering functions
3. Client Project - Data Cleaning Script (remove duplicates, filter data)
"""

# ============================================================
# HANDS-ON TASK 1: DATA STRUCTURES DEMO
# ============================================================
def data_structures_demo():
    print("=" * 50)
    print("DATA STRUCTURES DEMO")
    print("=" * 50)

    # LIST - ordered, mutable
    student_scores = [85, 92, 78, 90, 65]
    print(f"List (scores): {student_scores}")

    # TUPLE - ordered, immutable (good for fixed records)
    student_record = ("Sanjay", "BCA", 2026)
    print(f"Tuple (record): {student_record}")

    # DICTIONARY - key-value pairs
    student_info = {"name": "Sanjay", "course": "BCA", "year": 2026, "marks": 89}
    print(f"Dictionary: {student_info}")

    # SET - unordered, unique values only
    unique_subjects = {"Python", "SQL", "Statistics", "Python"}  # duplicate auto-removed
    print(f"Set (unique subjects): {unique_subjects}")

    # LIST COMPREHENSION - transform data in one line
    doubled_scores = [score * 2 for score in student_scores]
    print(f"Doubled scores (list comprehension): {doubled_scores}")

    passed_scores = [score for score in student_scores if score >= 80]
    print(f"Scores >= 80 (filtering with comprehension): {passed_scores}")


# ============================================================
# HANDS-ON TASK 2: FUNCTIONS, LAMBDA, RECURSION
# ============================================================
def sum_of_squares(numbers):
    """Regular function: returns sum of squares of a list of numbers"""
    return sum(n ** 2 for n in numbers)


def filter_data(data, condition):
    """
    Higher-order function: filters a list based on a condition function.
    condition should be a function (or lambda) that returns True/False.
    """
    return [item for item in data if condition(item)]


def factorial_recursive(n):
    """Recursion example: n! = n * (n-1)!"""
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def functions_demo():
    print("\n" + "=" * 50)
    print("FUNCTIONS, LAMBDA & RECURSION DEMO")
    print("=" * 50)

    numbers = [1, 2, 3, 4, 5]
    print(f"Numbers: {numbers}")
    print(f"Sum of squares: {sum_of_squares(numbers)}")

    # LAMBDA FUNCTIONS
    is_even = lambda x: x % 2 == 0
    square = lambda x: x ** 2

    even_numbers = filter_data(numbers, is_even)
    print(f"Even numbers (using lambda + filter_data): {even_numbers}")

    squared_numbers = list(map(square, numbers))
    print(f"Squared numbers (using lambda + map): {squared_numbers}")

    # RECURSION
    for n in [3, 5, 7]:
        print(f"Factorial of {n} = {factorial_recursive(n)}")


# ============================================================
# CLIENT PROJECT: DATA CLEANING SCRIPT
# ============================================================
def remove_duplicates(records):
    """
    Removes duplicate records from a list of dictionaries.
    Uses a set of seen tuples to track what's already been added.
    """
    seen = set()
    cleaned = []
    for record in records:
        # Convert dict to a tuple of items so it can be hashed/checked in a set
        identifier = tuple(record.items())
        if identifier not in seen:
            seen.add(identifier)
            cleaned.append(record)
    return cleaned


def filter_invalid_records(records):
    """
    Filters out records with missing/invalid values (None, empty string,
    or negative age/salary).
    """
    def is_valid(record):
        if record.get("name") in (None, ""):
            return False
        if record.get("age") is None or record.get("age") < 0:
            return False
        if record.get("salary") is None or record.get("salary") < 0:
            return False
        return True

    return list(filter(is_valid, records))


def client_project_demo():
    print("\n" + "=" * 50)
    print("CLIENT PROJECT: DATA CLEANING SCRIPT")
    print("=" * 50)

    # Sample "dirty" dataset with duplicates and invalid entries
    raw_records = [
        {"name": "Arun", "age": 25, "salary": 35000},
        {"name": "Divya", "age": 30, "salary": 42000},
        {"name": "Arun", "age": 25, "salary": 35000},   # duplicate
        {"name": "", "age": 28, "salary": 30000},       # invalid: empty name
        {"name": "Karthik", "age": -5, "salary": 40000},  # invalid: negative age
        {"name": "Meena", "age": 27, "salary": -1000},  # invalid: negative salary
        {"name": "Divya", "age": 30, "salary": 42000},   # duplicate
        {"name": "Priya", "age": 24, "salary": 38000},
    ]

    print(f"\nOriginal records ({len(raw_records)} total):")
    for r in raw_records:
        print(f"  {r}")

    step1 = remove_duplicates(raw_records)
    print(f"\nAfter removing duplicates ({len(step1)} remaining):")
    for r in step1:
        print(f"  {r}")

    step2 = filter_invalid_records(step1)
    print(f"\nAfter filtering invalid records ({len(step2)} remaining):")
    for r in step2:
        print(f"  {r}")

    print(f"\nSummary: {len(raw_records)} raw -> {len(step2)} clean records")


if __name__ == "__main__":
    data_structures_demo()
    functions_demo()
    client_project_demo()
