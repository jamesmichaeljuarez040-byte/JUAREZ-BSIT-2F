"""
Assessment 3.7: Sorting Algorithms
Name used: JUAREZ
Sorting method: Bubble Sort
"""

NAME = "JUAREZ"


def build_unsorted_array(name):
    """Keep letters only, discard symbols, and discard duplicate letters."""
    result = []
    for ch in name.upper():
        if ch.isalpha() and ch not in result:
            result.append(ch)
    return result


def bubble_sort(arr):
    """Sort a copy of arr in ascending (A to Z) order using Bubble Sort."""
    data = arr[:]
    n = len(data)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        print(f"Pass {i + 1}: {data}")
        if not swapped:
            break
    return data


if __name__ == "__main__":
    unsorted_array = build_unsorted_array(NAME)
    print("Unsorted array:", unsorted_array)
    print()
    sorted_array = bubble_sort(unsorted_array)
    print()
    print("Sorted array:  ", sorted_array)
