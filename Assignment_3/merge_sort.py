# ==========================================================
# MERGE SORT
# ==========================================================

import random
import time


# ----------------------------------------------------------
# MERGE FUNCTION
# ----------------------------------------------------------

def merge(left, right):

    result = []

    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ----------------------------------------------------------
# MERGE SORT FUNCTION
# ----------------------------------------------------------

def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# ----------------------------------------------------------
# FUNCTION TO MEASURE TIME
# ----------------------------------------------------------

def measure_time(arr):

    copied_arr = arr.copy()

    start = time.time()

    merge_sort(copied_arr)

    end = time.time()

    return end - start


# ----------------------------------------------------------
# DATASETS
# ----------------------------------------------------------

sizes = [1000, 5000, 10000]

for size in sizes:

    print("\n===================================")
    print("MERGE SORT - DATA SIZE:", size)
    print("===================================")

    random_data = [random.randint(1, 10000) for _ in range(size)]

    sorted_data = list(range(size))

    reverse_data = list(range(size, 0, -1))

    print("Random Data:",
          measure_time(random_data), "seconds")

    print("Sorted Data:",
          measure_time(sorted_data), "seconds")

    print("Reverse Sorted Data:",
          measure_time(reverse_data), "seconds")


# ----------------------------------------------------------
# THEORY
# ----------------------------------------------------------

# Best Case:
# O(n log n)

# Average Case:
# O(n log n)

# Worst Case:
# O(n log n)

# Stable:
# Yes

# In-place:
# No