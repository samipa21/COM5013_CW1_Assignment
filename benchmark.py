
import random
import timeit

from library.algorithms import lower_bound, merge_sort


def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def bubble_sort(items):
    data = list(items)
    for end in range(len(data) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
                swapped = True
        if not swapped:
            break
    return data


def best_time(function, number):
    return min(timeit.repeat(function, number=number, repeat=3)) / number


print("Search for the last item (microseconds per search)")
for size in (1_000, 10_000, 100_000, 1_000_000):
    data = list(range(size))
    target = size - 1
    linear = best_time(lambda: linear_search(data, target), 5) * 1e6
    binary = best_time(lambda: lower_bound(data, target), 1000) * 1e6
    print(f"n={size:>9,}  linear={linear:>10.1f}  binary={binary:.2f}")

print("Sort random numbers (milliseconds)")
rng = random.Random(1)
for size in (200, 1_000, 5_000):
    data = [rng.random() for _ in range(size)]
    bubble = best_time(lambda: bubble_sort(data), 1) * 1e3
    merge = best_time(lambda: merge_sort(data), 1) * 1e3
    print(f"n={size:>6,}  bubble={bubble:>9.1f}  merge={merge:.1f}")
