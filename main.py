def bubble_sort(values):
    """Return an ascending list of the provided values using bubble sort.

    Args:
        values: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    # This bubble_sort function has been refactored.
    values = list(values)

    for i in range(len(values) - 1):
        swapped = False

        for j in range(len(values) - 1 - i):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of the squares of the numbers.
    """
    # This sum_of_squares function has been simplified.
    return sum(number ** 2 for number in numbers)
