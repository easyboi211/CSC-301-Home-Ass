import time

# Original array
arr = [5, 8, 16, 10, 3, 1, 4]

def bubble_sort(a):
    a = a.copy()
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def selection_sort(a):
    a = a.copy()
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a

def insertion_sort(a):
    a = a.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and key < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

# Measure time
def measure_time(sort_func, name):
    start = time.perf_counter()
    sorted_arr = sort_func(arr)
    end = time.perf_counter()
    print(f"{name}:")
    print("Sorted Array:", sorted_arr)
    print("Running Time:", end - start, "seconds\n")

# Run tests
measure_time(bubble_sort, "Bubble Sort")
measure_time(selection_sort, "Selection Sort")
measure_time(insertion_sort, "Insertion Sort")

# Python built-in sort
start = time.perf_counter()
sorted_builtin = sorted(arr)
end = time.perf_counter()
print("Built-in Sort:")
print("Sorted Array:", sorted_builtin)
print("Running Time:", end - start, "seconds")
