#!/usr/bin/env python3

class Book:
    """Models a book that a user can read online."""

    def __init__(self, title, page_count):
        # Both values are required; page_count goes through the setter below
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the book's total number of pages."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # Only accept whole numbers; otherwise print a message and keep the old value
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning to the next page."""
        print("Flipping the page...wow, you read fast!")
        