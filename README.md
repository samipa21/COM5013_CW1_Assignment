# University Library System (COM5013 CW1)

A command-line library application using a hash map, a sorted list with binary search,
merge sort, a min-heap and a linked-list queue.

## Run (Python 3.10 or later, nothing to install)

    python main.py          # the application
    python -m unittest -v   # the tests
    python benchmark.py     # the timing comparison

## Layout

    library/structures.py   HashMap, Queue, MinHeap
    library/algorithms.py   merge_sort, lower_bound (binary search)
    library/models.py       Item
    library/catalogue.py    Library: the operations users need
    tests/test_library.py   automated tests
