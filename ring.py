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

    def drain(self, n):
        """Remove and return up to n of the oldest items, oldest first."""
        out = []
        for _ in range(min(n, len(self.items))):
            out.append(self.items.pop(0))
        return out
