# ==========================================================
# INSERTION SORT
# ==========================================================

import random
import time


# ----------------------------------------------------------
# INSERTION SORT FUNCTION
# ----------------------------------------------------------

def insertion_sort(arr):

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# ----------------------------------------------------------
# FUNCTION TO MEASURE TIME
# ----------------------------------------------------------

def measure_time(arr):

    copied_arr = arr.copy()

    start = time.time()

    insertion_sort(copied_arr)

    end = time.time()

    return end - start


# ----------------------------------------------------------
# DATASETS
# ----------------------------------------------------------

sizes = [1000, 5000, 10000]

for size in sizes:

    print("\n===================================")
    print("INSERTION SORT - DATA SIZE:", size)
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
# O(n)

# Average Case:
# O(n^2)

# Worst Case:
# O(n^2)

# Stable:
# Yes

# In-place:
# Yes