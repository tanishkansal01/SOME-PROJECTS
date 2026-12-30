"""Compare operation counts of bubble sort vs insertion sort."""

from __future__ import annotations


def bubble_sort_count(values: list[int]) -> tuple[list[int], int]:
    """Return (sorted_list, comparisons) using bubble sort."""
    arr = list(values)
    comps = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            comps += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr, comps


def insertion_sort_count(values: list[int]) -> tuple[list[int], int]:
    """Return (sorted_list, comparisons) using insertion sort."""
    arr = list(values)
    comps = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        arr[j + 1] = key
    return arr, comps


if __name__ == "__main__":
    sample = [5, 1, 4, 2, 8, 3, 7, 6]
    b_res, b_comps = bubble_sort_count(sample)
    i_res, i_comps = insertion_sort_count(sample)
    print(f"Sorted        : {b_res}")
    print(f"Bubble comps  : {b_comps}")
    print(f"Insertion cmp : {i_comps}")
