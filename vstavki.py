import time
import tracemalloc

def measure_performance(f):
    def w(*a):
        tracemalloc.start()
        t = time.perf_counter_ns()
        r = f(*a)
        elapsed_ns = time.perf_counter_ns() - t
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        print(f"Время: {elapsed_ns} нс, Память: {peak / 1024:.2f} КБ")
        return r
    return w

@measure_performance
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr

# Проверка работы
numbers = [12, 11, 13, 5, 6, 45, 434, 77, 23, 44]
print("Отсортированный список:", insertion_sort(numbers))
