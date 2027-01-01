import unittest
from app.library import Library


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.library = Library()
        self.library.add_book(1, "Clean Code", "Robert C. Martin")

    def test_add_and_get_book(self):
        book = self.library.get_book(1)
        self.assertEqual(book.title, "Clean Code")
        self.assertTrue(book.available)

    def test_borrow_and_return(self):
        self.assertFalse(self.library.borrow_book(1).available)
        self.assertTrue(self.library.return_book(1).available)

    def test_duplicate_id_rejected(self):
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.library.add_book(1, "Other", "Author")

    def test_blank_title_rejected(self):
        with self.assertRaisesRegex(ValueError, "title cannot be empty"):
            self.library.add_book(2, "   ", "Author")

    def test_invalid_id_rejected(self):
        for invalid in (0, -1, True, "1"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    self.library.add_book(invalid, "Title", "Author")

    def test_missing_book(self):
        with self.assertRaisesRegex(KeyError, "book not found"):
            self.library.get_book(99)

    def test_double_borrow_rejected(self):
        self.library.borrow_book(1)
        with self.assertRaisesRegex(ValueError, "already borrowed"):
            self.library.borrow_book(1)

    def test_double_return_rejected(self):
        with self.assertRaisesRegex(ValueError, "already available"):
            self.library.return_book(1)

    def test_control_characters_rejected(self):
        with self.assertRaises(ValueError):
            self.library.add_book(2, "Book\nInjected", "Author")

    def test_sorted_listing(self):
        self.library.add_book(3, "Zebra", "A")
        self.library.add_book(2, "Apple", "B")
        self.assertEqual([b.book_id for b in self.library.list_books()], [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
