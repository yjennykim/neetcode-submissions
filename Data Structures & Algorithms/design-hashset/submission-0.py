class MyHashSet:

    def __init__(self):
        self.cap = 1_000_000
        self.store = [None] * self.cap

    def add(self, key: int) -> None:
        i = hash(key) % self.cap
        self.store[i] = key

    def remove(self, key: int) -> None:
        i = hash(key) % self.cap
        self.store[i] = None

    def contains(self, key: int) -> bool:
        i = hash(key) % self.cap
        return self.store[i] is not None


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)