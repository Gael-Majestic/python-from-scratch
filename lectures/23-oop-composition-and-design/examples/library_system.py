# Lecture 23 - a small system designed with objects: the library from the lecture.
#
# Requirements: members borrow and return books; at most 3 books per member; a book on loan cannot be
# borrowed by someone else; the library adds books, registers members, searches by title and lists
# the books on loan.
#
# Run:  python lectures/23-oop-composition-and-design/examples/library_system.py

MAX_BOOKS = 3


class Book:
    """Knows its own details and who has it."""

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.borrower = None  # a Member, or None when the book is on the shelf

    def is_available(self):
        return self.borrower is None

    def __repr__(self):
        return f"Book({self.title!r})"


class Member:
    """Knows who they are and which books they have."""

    def __init__(self, name):
        self.name = name
        self.books = []  # composition: a member has books (while borrowed)

    def can_borrow(self):
        return len(self.books) < MAX_BOOKS


class Library:
    """Owns the books, registers members, and enforces the lending rules in ONE place."""

    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)

    def register(self, member):
        self.members.append(member)

    def _find(self, title):
        for book in self.books:
            if book.title == title:
                return book
        raise LookupError(f"no book titled {title!r}")

    def lend(self, title, member):
        book = self._find(title)
        if not book.is_available():
            raise ValueError(f"{title!r} is on loan to {book.borrower.name}")
        if not member.can_borrow():
            raise ValueError(f"{member.name} already has {MAX_BOOKS} books")
        book.borrower = member  # the two changes always happen together
        member.books.append(book)
        return f"{member.name} borrowed {title!r}"

    def take_back(self, title, member):
        book = self._find(title)
        if book.borrower is not member:
            raise ValueError(f"{member.name} does not have {title!r}")
        book.borrower = None
        member.books.remove(book)
        return f"{member.name} returned {title!r}"

    def search(self, text):
        return [book.title for book in self.books if text.lower() in book.title.lower()]

    def on_loan(self):
        return {book.title: book.borrower.name for book in self.books if not book.is_available()}

    def check_rules(self):
        """The invariants: they must hold after EVERY operation."""
        for member in self.members:
            assert len(member.books) <= MAX_BOOKS
            for book in member.books:
                assert book.borrower is member
        for book in self.books:
            assert book.borrower is None or book in book.borrower.books


library = Library()
for title, author in [
    ("Dune", "Frank Herbert"),
    ("Things Fall Apart", "Chinua Achebe"),
    ("Long Walk to Freedom", "Nelson Mandela"),
    ("Half of a Yellow Sun", "Chimamanda Ngozi Adichie"),
    ("The Hobbit", "J. R. R. Tolkien"),
]:
    library.add_book(Book(title, author))
thandi, ben = Member("Thandi"), Member("Ben")
library.register(thandi)
library.register(ben)

scenario = [
    ("lend", "Dune", thandi),
    ("lend", "Dune", ben),  # refused: on loan
    ("lend", "Things Fall Apart", thandi),
    ("lend", "Long Walk to Freedom", thandi),
    ("lend", "The Hobbit", thandi),  # refused: limit of 3
    ("take_back", "Dune", ben),  # refused: Ben does not have it
    ("take_back", "Dune", thandi),
    ("lend", "Dune", ben),
]
for action, title, member in scenario:
    try:
        message = getattr(library, action)(title, member)  # call library.lend or library.take_back
    except ValueError as error:
        message = f"refused: {error}"
    library.check_rules()  # the design guarantees these never fail
    print(f"{action:<10} {title!r:<24} {member.name:<7} -> {message}")

print(f"\nsearch('of'):  {library.search('of')}")
print(f"on loan:       {library.on_loan()}")
print(f"Thandi has:    {[b.title for b in thandi.books]}")

assert library.on_loan() == {"Dune": "Ben", "Things Fall Apart": "Thandi", "Long Walk to Freedom": "Thandi"}
assert library.search("of") == ["Half of a Yellow Sun"]
