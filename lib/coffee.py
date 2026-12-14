#!/usr/bin/env python3

class Coffee:
    """Models a coffee sold by the bookstore."""

    def __init__(self, size, price):
        # Both values are required; size goes through the setter below
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee's size."""
        return self._size

    @size.setter
    def size(self, value):
        # Only the three menu sizes are allowed (case-sensitive)
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Leave a tip, which raises the price by 1."""
        print("This coffee is great, here's a tip!")
        self.price += 1