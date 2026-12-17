"""Sorting and searching algorithms."""


def merge_sort(items, key=lambda item: item):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(right[j]) < key(left[i]):
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def lower_bound(sorted_items, target, key=lambda item: item):
    low, high = 0, len(sorted_items)
    while low < high:
        middle = (low + high) // 2
        if key(sorted_items[middle]) < target:
            low = middle + 1
        else:
            high = middle
    return low
