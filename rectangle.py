"""
Custom Classes in Python
========================
Rectangle class satisfying all three requirements:
  1. Initialised with length: int and width: int
  2. Iterable (implements __iter__)
  3. Iteration yields {'length': <value>} then {'width': <value>}
"""


class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}


# ── quick demo ──────────────────────────────────────────────
if __name__ == '__main__':
    rect = Rectangle(10, 5)
    for dimension in rect:
        print(dimension)
    # Output:
    # {'length': 10}
    # {'width': 5}
