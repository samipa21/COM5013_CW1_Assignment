"""Classes describing the things the library stores."""
from dataclasses import dataclass, field
from datetime import date
from typing import Optional

from library.structures import Queue


@dataclass
class Item:

    item_id: int
    title: str
    author: str
    kind: str = "book"
    borrower: Optional[str] = None
    due_date: Optional[date] = None
    reservations: Queue = field(default_factory=Queue)

    @property
    def is_available(self):
        return self.borrower is None

    def __str__(self):
        status = "available" if self.is_available else f"on loan until {self.due_date}"
        return f"[{self.item_id}] {self.title} by {self.author} ({self.kind}) - {status}"
