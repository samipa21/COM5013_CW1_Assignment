import random
import unittest
from datetime import date, timedelta

from library.algorithms import lower_bound, merge_sort
from library.catalogue import LOAN_DAYS, Library, LibraryError
from library.structures import HashMap, MinHeap, Queue

TODAY = date(2026, 1, 1)


class TestStructures(unittest.TestCase):
    def test_empty_structures(self):
        self.assertIsNone(HashMap().get(1))
        self.assertFalse(HashMap().remove(1))
        self.assertIsNone(Queue().dequeue())
        self.assertIsNone(MinHeap().pop())
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(lower_bound([], 5), 0)

    def test_zero_and_none_values(self):
        table = HashMap()
        table.put(0, 0)
        self.assertEqual(table.get(0), 0)
        self.assertEqual(merge_sort([0, 0, 0]), [0, 0, 0])

    def test_collisions_and_resizing(self):
        table = HashMap(capacity=1)
        for number in range(100):
            table.put(number * 8, number)
        self.assertEqual(len(table), 100)
        self.assertTrue(table.remove(8))
        self.assertIsNone(table.get(8))
        self.assertEqual(table.get(16), 2)

    def test_integers_over_64_bits(self):
        big = 2**100
        table = HashMap()
        table.put(big, "big")
        self.assertEqual(table.get(big), "big")
        self.assertEqual(merge_sort([big, 1, -big]), [-big, 1, big])

    def test_queue_order(self):
        queue = Queue()
        for name in ("a", "b", "c"):
            queue.enqueue(name)
        self.assertEqual([queue.dequeue() for _ in range(3)], ["a", "b", "c"])
        self.assertEqual(len(queue), 0)

    def test_heap_and_sort_match_built_in(self):
        rng = random.Random(1)
        numbers = [rng.randrange(1000) for _ in range(2000)]
        heap = MinHeap()
        for number in numbers:
            heap.push(number)
        self.assertEqual([heap.pop() for _ in numbers], sorted(numbers))
        self.assertEqual(merge_sort(numbers), sorted(numbers))


class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.library = Library()
        self.library.bulk_load([(1, "Python Basics", "A"), (2, "Algorithms", "B"),
                                (3, "python Advanced", "C")])

    def test_titles_are_sorted(self):
        self.library.add_item(4, "Networks", "D")
        self.assertEqual([i.item_id for i in self.library.all_items()], [2, 4, 3, 1])

    def test_prefix_search_ignores_case(self):
        self.assertEqual([i.item_id for i in self.library.search_title("PYTH")], [3, 1])
        self.assertEqual(self.library.search_title("zzz"), [])
        self.assertEqual(self.library.search_title("  "), [])

    def test_invalid_input(self):
        for bad in ((1, "Copy", "A"), (-1, "T", "A"), ("5", "T", "A"), (5, " ", "A")):
            with self.assertRaises(LibraryError):
                self.library.add_item(*bad)
        self.assertEqual(len(self.library), 3)

    def test_failed_bulk_load_stays_consistent(self):
        with self.assertRaises(LibraryError):
            self.library.bulk_load([(8, "New", "A"), (1, "Duplicate", "B")])
        self.assertEqual(len(self.library.all_items()), len(self.library))

    def test_borrow_and_return(self):
        due = self.library.borrow(1, "Sam", TODAY)
        self.assertEqual(due, TODAY + timedelta(days=LOAN_DAYS))
        with self.assertRaises(LibraryError):
            self.library.borrow(1, "Alex", TODAY)
        with self.assertRaises(LibraryError):
            self.library.remove_item(1)
        self.assertIsNone(self.library.return_item(1))
        with self.assertRaises(LibraryError):
            self.library.return_item(1)

    def test_reservation_order(self):
        self.library.borrow(1, "Sam", TODAY)
        self.library.reserve(1, "Alex")
        self.library.reserve(1, "Jo")
        with self.assertRaises(LibraryError):
            self.library.reserve(1, "Alex")
        self.assertEqual(self.library.return_item(1), "Alex")
        with self.assertRaises(LibraryError):
            self.library.borrow(1, "Jo", TODAY)
        self.library.borrow(1, "Alex", TODAY)
        self.assertEqual(self.library.return_item(1), "Jo")

    def test_overdue_order_and_repeatable(self):
        self.library.borrow(1, "Sam", TODAY + timedelta(days=2))
        self.library.borrow(2, "Alex", TODAY)
        later = TODAY + timedelta(days=30)
        self.assertEqual([i.item_id for i in self.library.overdue(later)], [2, 1])
        self.assertEqual([i.item_id for i in self.library.overdue(later)], [2, 1])

    def test_reborrow_same_day_listed_once(self):
        self.library.borrow(1, "Sam", TODAY)
        self.library.return_item(1)
        self.library.borrow(1, "Sam", TODAY)
        self.assertEqual(len(self.library.overdue(TODAY + timedelta(days=30))), 1)

    def test_not_overdue_on_due_date(self):
        due = self.library.borrow(1, "Sam", TODAY)
        self.assertEqual(self.library.overdue(due), [])

    def test_remove_item(self):
        self.library.remove_item(2)
        self.assertIsNone(self.library.find_by_id(2))
        self.assertEqual(self.library.search_title("alg"), [])


class TestLargeScale(unittest.TestCase):
    def test_one_million_items(self):
        library = Library()
        library.bulk_load((n, f"Title {n:07d}", "Author") for n in range(1_000_000))
        self.assertEqual(len(library), 1_000_000)
        self.assertEqual(library.find_by_id(999_999).title, "Title 0999999")
        self.assertEqual(len(library.search_title("Title 0500000")), 1)


if __name__ == "__main__":
    unittest.main()
