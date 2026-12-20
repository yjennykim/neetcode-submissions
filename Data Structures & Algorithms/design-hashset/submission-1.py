class MyHashSet:

    def __init__(self):
        self.cap = 1000
        self.store = [[]] * self.cap

    def add(self, key: int) -> None:
        i = hash(key) % self.cap
        if key in self.store[i]:
            return 
            
        self.store[i].append(key)

    def remove(self, key: int) -> None:
        i = hash(key) % self.cap
        if key in self.store[i]:
            self.store[i].remove(key)

    def contains(self, key: int) -> bool:
        i = hash(key) % self.cap
        if key in self.store[i]:
            return True
        
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)