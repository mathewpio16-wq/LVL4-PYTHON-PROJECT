"""Bubble sort cases by descending priority."""
from database import get_all_cases


def bubble_sort_cases(cases):
    # Copy the list so sorting does not reorder the caller's records.
    result = cases.copy()
    for i in range(len(result) - 1):
        swapped = False
        # Each pass leaves the lowest remaining priority at the end.
        for j in range(len(result) - 1 - i):
            if result[j]["priority"] < result[j + 1]["priority"]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        # Stop early when a complete pass makes no swaps.
        if not swapped:
            break
    return result


def sort_cases_from_db(actor):
    return bubble_sort_cases(get_all_cases(actor))
