"""
Module for calculating statistics and processing numbers.
"""

import math

# Define constants for calculation types
CALCULATION_TYPES = {
    "sum": "Calculate the sum of a list of numbers",
    "avg": "Calculate the average of a list of numbers",
    "max": "Find the maximum number in a list",
    "min": "Find the minimum number in a list"
}


def calculate_sum(numbers):
    """
    Calculate the sum of a list of numbers.

    Args:
        numbers (list): A list of numbers.

    Returns:
        float: The sum of the numbers.
    """
    return sum(numbers)


def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.

    Args:
        numbers (list): A list of numbers.

    Returns:
        float: The average of the numbers.

    Raises:
        ZeroDivisionError: If the input list is empty.
    """
    if not numbers:
        raise ZeroDivisionError("Cannot calculate average of an empty list")
    return sum(numbers) / len(numbers)


def find_max(numbers):
    """
    Find the maximum number in a list.

    Args:
        numbers (list): A list of numbers.

    Returns:
        float: The maximum number in the list.

    Raises:
        ValueError: If the input list is empty.
    """
    if not numbers:
        raise ValueError("Cannot find max of an empty list")
    return max(numbers)


def find_min(numbers):
    """
    Find the minimum number in a list.

    Args:
        numbers (list): A list of numbers.

    Returns:
        float: The minimum number in the list.

    Raises:
        ValueError: If the input list is empty.
    """
    if not numbers:
        raise ValueError("Cannot find min of an empty list")
    return min(numbers)


def filter_positive_numbers(numbers):
    """
    Filter out non-positive numbers from a list.

    Args:
        numbers (list): A list of numbers.

    Returns:
        list: A list of positive numbers.
    """
    return [num for num in numbers if num > 0]


def process_numbers(numbers):
    """
    Process a list of numbers by filtering out non-positive numbers and calculating statistics.

    Args:
        numbers (list): A list of numbers.

    Returns:
        tuple: A tuple containing the sum, average, max, and min of the positive numbers.
    """
    positive_numbers = filter_positive_numbers(numbers)
    if not positive_numbers:
        raise ValueError("No positive numbers in the input list")
    total = calculate_sum(positive_numbers)
    average = calculate_average(positive_numbers)
    max_num = find_max(positive_numbers)
    min_num = find_min(positive_numbers)
    return total, average, max_num, min_num


def print_numbers(numbers):
    """
    Print a list of numbers and their statistics.

    Args:
        numbers (list): A list of numbers.
    """
    print("Numbers:", numbers)
    try:
        total = calculate_sum(numbers)
        average = calculate_average(numbers)
        max_num = find_max(numbers)
        print("Sum:", total)
        print("Average:", average)
        print("Max:", max_num)
    except (ZeroDivisionError, ValueError) as e:
        print("Error:", str(e))


# Example usage
numbers = [10, -3, 25, 0, 7, -1, 4, 18]
try:
    total, average, max_num, min_num = process_numbers(numbers)
    print("Sum of positive numbers:", total)
    print("Average of positive numbers:", average)
    print("Max of positive numbers:", max_num)
    print("Min of positive numbers:", min_num)
except ValueError as e:
    print("Error:", str(e))
print_numbers(numbers)
