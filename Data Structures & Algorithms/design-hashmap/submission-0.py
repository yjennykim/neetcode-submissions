class MyHashMap:
    """
    [
        
    ]
    """
    def __init__(self):
        self.cap = 1000
        self.store = [[] for _ in range(self.cap)] # Now every bucket has its own independent list.

    def put(self, key: int, value: int) -> None:
        i = hash(key) % self.cap
        for idx, (k,v) in enumerate(self.store[i]):
            if k == key:
                self.store[i][idx] = (key, value)
                return
        self.store[i].append((key, value))


    def get(self, key: int) -> int:
        i = hash(key) % self.cap
        for k,v in self.store[i]:
            if k == key:
                return v
        return -1
        
    def remove(self, key: int) -> None:
        i = hash(key) % self.cap
        for idx, (k,v) in enumerate(self.store[i]):
            if k == key:
                del self.store[i][idx]
                return