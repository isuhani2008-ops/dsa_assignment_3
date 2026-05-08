# ==========================================================
# QUICK SORT
# ==========================================================

import random
import time


# ----------------------------------------------------------
# QUICK SORT FUNCTION
# ----------------------------------------------------------

def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    # Random pivot selection
    pivot = random.choice(arr)

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


# ----------------------------------------------------------
# FUNCTION TO MEASURE TIME
# ----------------------------------------------------------

def measure_time(arr):

    copied_arr = arr.copy()

    start = time.time()

    quick_sort(copied_arr)

    end = time.time()

    return end - start


# ----------------------------------------------------------
# DATASETS
# ----------------------------------------------------------

sizes = [1000, 5000, 10000]

for size in sizes:

    print("\n===================================")
    print("QUICK SORT - DATA SIZE:", size)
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
# O(n^2)

# Worst case occurs when pivot selection is poor.

# Stable:
# No

# In-place:
# No (this implementation uses extra lists)