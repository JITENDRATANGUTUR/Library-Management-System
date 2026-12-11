
from models import Book, Member, Magazine, DVD


book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Times of India", 2, 123123)
dvd = DVD("Avengers: Doomsday", 3, 315)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())

    bob.borrow(book)

except ValueError as e:
    print("Could not borrow:", e)


# 2. Borrowing limit error
try:
    bob.borrow(magazine)
    bob.borrow(dvd)

except ValueError as e:
    print("Borrowing error:", e)


# 3. Not-borrowed error
try:
    bob.return_item(dvd)

except ValueError as e:
    print("Return error:", e)


# 4. Polymorphism
items = [book, magazine, dvd]

for item in items:
    print(
        item.describe(),
        "-> late fee for 3 days: Rs",
        item.late_fee(3)
    )


# 5. Shared class attribute
print("Total items created:", Book.total_items)
