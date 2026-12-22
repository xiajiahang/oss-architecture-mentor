"""A bounded cache for a local architecture lesson."""

from collections import OrderedDict


class Recent:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._items = OrderedDict()

    def put(self, key, value):
        self._items[key] = value
        self._items.move_to_end(key)
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)

    def get(self, key):
        value = self._items[key]
        self._items.move_to_end(key)
        return value
