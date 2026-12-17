"""Text menu for the library system. Run with: python main.py"""
from library.catalogue import Library, LibraryError

SAMPLE_ITEMS = [
    (1, "Introduction to Algorithms", "Cormen"),
    (2, "Clean Code", "Martin"),
    (3, "Database System Concepts", "Silberschatz"),
    (4, "Computer Networks", "Tanenbaum"),
    (5, "Design Patterns", "Gamma"),
]

MENU = """
1. List all items      2. Search by title   3. Find by ID
4. Add item            5. Remove item       6. Borrow
7. Return              8. Reserve           9. Overdue items
0. Exit
"""


def ask_id():
    text = input("Item ID: ").strip()
    if not (text.isascii() and text.isdigit()):
        raise LibraryError("Item ID must be a whole number.")
    return int(text)


def show(items):
    if not items:
        print("Nothing found.")
    for item in items:
        print(item)


def handle(library, choice):
    if choice == "1":
        show(library.all_items())
    elif choice == "2":
        show(library.search_title(input("Title starts with: ")))
    elif choice == "3":
        item = library.find_by_id(ask_id())
        show([item] if item else [])
    elif choice == "4":
        library.add_item(ask_id(), input("Title: "), input("Author: "))
        print("Added.")
    elif choice == "5":
        library.remove_item(ask_id())
        print("Removed.")
    elif choice == "6":
        due = library.borrow(ask_id(), input("Your name: "))
        print(f"Borrowed. Due back {due}.")
    elif choice == "7":
        waiting = library.return_item(ask_id())
        print(f"Returned. Now held for {waiting}." if waiting else "Returned.")
    elif choice == "8":
        library.reserve(ask_id(), input("Your name: "))
        print("Reserved.")
    elif choice == "9":
        show(library.overdue())
    else:
        print("Please choose a number from the menu.")


def main():
    library = Library()
    library.bulk_load(SAMPLE_ITEMS)
    while True:
        print(MENU)
        try:
            choice = input("Choose: ").strip()
            if choice == "0":
                break
            handle(library, choice)
        except LibraryError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
