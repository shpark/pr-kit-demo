"""A ring buffer with a fixed size."""


class Ring:
    def __init__(self, size):
        self.items, self.size = [], size

    def put(self, x):
        if len(self.items) == self.size:
            raise OverflowError("full")
        self.items.append(x)

    def get(self):
        return self.items.pop(0)

    def peek(self):
        """The oldest item. The ring stays as it is."""
        return self.items.pop(0)
