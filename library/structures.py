
class HashMap:
    """Hash map that resolves collisions with separate chaining."""

    MAX_LOAD_FACTOR = 0.75

    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(max(1, capacity))]
        self._size = 0

    def __len__(self):
        return self._size

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[index] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self.MAX_LOAD_FACTOR:
            self._resize()

    def get(self, key):
        for existing_key, value in self._bucket(key):
            if existing_key == key:
                return value
        return None

    def remove(self, key):
        bucket = self._bucket(key)
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[index]
                self._size -= 1
                return True
        return False

    def _resize(self):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(len(old_buckets) * 2)]
        for bucket in old_buckets:
            for key, value in bucket:
                self._bucket(key).append((key, value))


class _Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    """First in, first out queue built on a linked list."""

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def enqueue(self, value):
        """Add to the back. O(1)."""
        node = _Node(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self):
        if self._head is None:
            return None
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.value

    def peek(self):
        return None if self._head is None else self._head.value

    def __contains__(self, value):
        """Linear search. O(n)."""
        node = self._head
        while node is not None:
            if node.value == value:
                return True
            node = node.next
        return False


class MinHeap:
    """Binary min-heap stored in a list; the smallest entry is at index 0."""

    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def push(self, entry):
        self._data.append(entry)
        self._sift_up(len(self._data) - 1)

    def peek(self):
        return self._data[0] if self._data else None

    def pop(self):
        if not self._data:
            return None
        smallest = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return smallest

    def _sift_up(self, child):
        while child > 0:
            parent = (child - 1) // 2
            if self._data[child] >= self._data[parent]:
                return
            self._data[child], self._data[parent] = self._data[parent], self._data[child]
            child = parent

    def _sift_down(self, parent):
        size = len(self._data)
        while True:
            smallest = parent
            for child in (2 * parent + 1, 2 * parent + 2):
                if child < size and self._data[child] < self._data[smallest]:
                    smallest = child
            if smallest == parent:
                return
            self._data[parent], self._data[smallest] = self._data[smallest], self._data[parent]
            parent = smallest
