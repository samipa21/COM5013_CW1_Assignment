
from datetime import date, timedelta

from library.algorithms import lower_bound, merge_sort
from library.models import Item
from library.structures import HashMap, MinHeap

LOAN_DAYS = 14


class LibraryError(Exception):
        """Raised when a request breaks a library rule."""


def _title_key(item):
    return (item.title.casefold(), item.item_id)


class Library:
    def __init__(self):
        self._items = HashMap()      # item_id -> Item
        self._by_title = []          # items kept in title order
        self._due = MinHeap()        # (due_date, item_id)

    def __len__(self):
        return len(self._items)

    def add_item(self, item_id, title, author, kind="book"):
        item = self._create(item_id, title, author, kind)
        position = lower_bound(self._by_title, _title_key(item), _title_key)
        self._by_title.insert(position, item)
        return item

    def bulk_load(self, rows):
        new_items = []
        try:
            for row in rows:
                new_items.append(self._create(*row))
        finally:
            self._by_title = merge_sort(self._by_title + new_items, _title_key)

    def _create(self, item_id, title, author, kind="book"):
        if not isinstance(item_id, int) or item_id < 0:
            raise LibraryError("Item ID must be a whole number, 0 or more.")
        if not title or not title.strip():
            raise LibraryError("Title cannot be empty.")
        if self._items.get(item_id) is not None:
            raise LibraryError(f"Item ID {item_id} already exists.")
        item = Item(item_id, title.strip(), author.strip(), kind)
        self._items.put(item_id, item)
        return item

    def find_by_id(self, item_id):
        return self._items.get(item_id)

    def search_title(self, prefix):
        prefix = prefix.strip().casefold()
        if not prefix:
            return []
        start = lower_bound(self._by_title, (prefix,), _title_key)
        matches = []
        for index in range(start, len(self._by_title)):
            item = self._by_title[index]
            if not item.title.casefold().startswith(prefix):
                break
            matches.append(item)
        return matches

    def all_items(self):
        return list(self._by_title)

    def remove_item(self, item_id):
        item = self._require(item_id)
        if not item.is_available:
            raise LibraryError("Cannot remove an item that is on loan.")
        del self._by_title[lower_bound(self._by_title, _title_key(item), _title_key)]
        self._items.remove(item_id)

    def borrow(self, item_id, member, today=None):
        item = self._require(item_id)
        member = self._require_member(member)
        if not item.is_available:
            raise LibraryError("Item is already on loan. You can reserve it.")
        if item.reservations.peek() not in (None, member):
            raise LibraryError("Item is reserved for another member.")
        if item.reservations.peek() == member:
            item.reservations.dequeue()
        item.borrower = member
        item.due_date = (today or date.today()) + timedelta(days=LOAN_DAYS)
        self._due.push((item.due_date, item.item_id))
        return item.due_date

    def reserve(self, item_id, member):
        item = self._require(item_id)
        member = self._require_member(member)
        if item.is_available and len(item.reservations) == 0:
            raise LibraryError("Item is available, so borrow it instead.")
        if item.borrower == member or member in item.reservations:
            raise LibraryError("You already have or have reserved this item.")
        item.reservations.enqueue(member)

    def return_item(self, item_id):
        item = self._require(item_id)
        if item.is_available:
            raise LibraryError("Item is not on loan.")
        item.borrower = None
        item.due_date = None
        return item.reservations.peek()

    def overdue(self, today=None):
        today = today or date.today()
        found, keep, seen = [], [], set()
        while self._due.peek() is not None and self._due.peek()[0] < today:
            due_date, item_id = self._due.pop()
            item = self._items.get(item_id)
            # Entries for returned items are out of date and are dropped here.
            if item is None or item.due_date != due_date or item_id in seen:
                continue
            seen.add(item_id)
            found.append(item)
            keep.append((due_date, item_id))
        for entry in keep:
            self._due.push(entry)
        return found

    def _require(self, item_id):
        item = self._items.get(item_id)
        if item is None:
            raise LibraryError(f"No item with ID {item_id}.")
        return item

    @staticmethod
    def _require_member(member):
        if not member or not member.strip():
            raise LibraryError("Member name cannot be empty.")
        return member.strip()
