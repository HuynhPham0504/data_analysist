import random
import time
import matplotlib.pyplot as plt

# Selection Sort
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Insertion Sort
def insertion_sort(arr):

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Merge Sort
def merge_sort(arr):

    if len(arr) > 1:

        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

    return arr


# Measure execution time
def measure_time(sort_function, arr):

    start = time.time()
    sort_function(arr)
    end = time.time()

    return end - start


# Main test
def main():

    sizes = [100, 300, 500, 800, 1000]

    selection_times = []
    insertion_times = []
    merge_times = []

    for n in sizes:

        data = [random.randint(1, 10000) for _ in range(n)]

        selection_times.append(
            measure_time(selection_sort, data.copy())
        )

        insertion_times.append(
            measure_time(insertion_sort, data.copy())
        )

        merge_times.append(
            measure_time(merge_sort, data.copy())
        )

        print(f"Finished test with n = {n}")

    # Plot graph
    plt.plot(sizes, selection_times, label="Selection Sort")
    plt.plot(sizes, insertion_times, label="Insertion Sort")
    plt.plot(sizes, merge_times, label="Merge Sort")

    plt.xlabel("Input Size (n)")
    plt.ylabel("Running Time (seconds)")
    plt.title("Sorting Algorithm Running Time")

    plt.legend()
    plt.grid(True)

    plt.show()


if __name__ == "__main__":
    main()