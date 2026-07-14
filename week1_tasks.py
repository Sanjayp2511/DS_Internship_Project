"""
WEEK 1: INTRODUCTION TO PYTHON PROGRAMMING
--------------------------------------------
Topics covered: variables, data types, operators, input/output,
conditional statements (if-else), loops (for, while).

This file contains:
1. Hands-On Task 1 - Temperature Converter
2. Hands-On Task 2 - Simple Calculator
3. Client Project - Average Temperature Processing Script
"""

# ============================================================
# HANDS-ON TASK 1: TEMPERATURE CONVERTER
# ============================================================
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit using the formula F = C*(9/5) + 32"""
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius using the formula C = (F-32)*(5/9)"""
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius


def temperature_converter_demo():
    print("=" * 50)
    print("TEMPERATURE CONVERTER")
    print("=" * 50)

    # Sample values instead of live input() so the script runs end-to-end
    sample_celsius_values = [0, 25, 37, 100]
    sample_fahrenheit_values = [32, 98.6, 212]

    for c in sample_celsius_values:
        f = celsius_to_fahrenheit(c)
        print(f"{c}°C  ->  {f:.2f}°F")

    print("-" * 50)

    for f in sample_fahrenheit_values:
        c = fahrenheit_to_celsius(f)
        print(f"{f}°F  ->  {c:.2f}°C")


# ============================================================
# HANDS-ON TASK 2: SIMPLE CALCULATOR
# ============================================================
def calculator(num1, num2, operation):
    """
    Basic calculator supporting +, -, *, /
    Demonstrates: operators, conditional statements (if-elif-else)
    """
    if operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "*":
        return num1 * num2
    elif operation == "/":
        if num2 == 0:
            return "Error: Division by zero"
        return num1 / num2
    else:
        return "Error: Invalid operation"


def calculator_demo():
    print("\n" + "=" * 50)
    print("SIMPLE CALCULATOR")
    print("=" * 50)

    test_cases = [
        (10, 5, "+"),
        (10, 5, "-"),
        (10, 5, "*"),
        (10, 5, "/"),
        (10, 0, "/"),
    ]

    for a, b, op in test_cases:
        result = calculator(a, b, op)
        print(f"{a} {op} {b} = {result}")


# ============================================================
# CLIENT PROJECT: AVERAGE TEMPERATURE PROCESSING SCRIPT
# ============================================================
def process_weekly_temperatures(temperatures):
    """
    Takes a list of daily temperatures (in Celsius) for a week
    and returns useful statistics.
    Demonstrates: loops (for), conditional statements, basic data processing.
    """
    total = 0
    highest = temperatures[0]
    lowest = temperatures[0]
    hot_days = 0  # days above 30°C

    for temp in temperatures:
        total += temp
        if temp > highest:
            highest = temp
        if temp < lowest:
            lowest = temp
        if temp > 30:
            hot_days += 1

    average = total / len(temperatures)

    return {
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "hot_days": hot_days,
    }


def client_project_demo():
    print("\n" + "=" * 50)
    print("CLIENT PROJECT: WEEKLY AVERAGE TEMPERATURE REPORT")
    print("=" * 50)

    # Sample dataset: temperatures recorded for 7 days (Mon-Sun), in Celsius
    weekly_temps = [28.5, 31.2, 29.8, 33.1, 27.4, 30.5, 32.0]
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    print("\nDaily Readings:")
    for day, temp in zip(days, weekly_temps):
        print(f"  {day}: {temp}°C")

    stats = process_weekly_temperatures(weekly_temps)

    print("\nWeekly Report:")
    print(f"  Average Temperature : {stats['average']:.2f}°C")
    print(f"  Highest Temperature : {stats['highest']}°C")
    print(f"  Lowest Temperature  : {stats['lowest']}°C")
    print(f"  Days above 30°C     : {stats['hot_days']}")


if __name__ == "__main__":
    temperature_converter_demo()
    calculator_demo()
    client_project_demo()
