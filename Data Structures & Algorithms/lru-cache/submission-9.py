class Node:
    def __init__(self, key=-1, value=None, nxt=None, prev=None):
        self.nxt = nxt
        self.prev = prev
        self.key = key
        self.value = value

class LRUCache:

    def __init__(self, capacity: int):
        self.kv = {} # key -> Node
        self.count = 0
        self.cap = capacity
        self.head = Node(-1)
        self.tail = Node(-1)

        self.tail.prev, self.head.nxt = self.head, self.tail

    def get(self, key: int) -> int:
        if key not in self.kv:
            return -1
        
        node = self.kv[key]
        self._move_to_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        
        if key not in self.kv:
            node = Node(key, value)  
            self.count += 1  
        else:
            node = self.kv[key]
            node.value = value
        
        self._move_to_front(node)
        self.kv[key] = node
        
        if self.count > self.cap:
            self._evict()

    def _remove(self, node: Node):
        if node.key not in self.kv:
            return 
        
        del self.kv[node.key]
        self.count -= 1

        prev, nxt = node.prev, node.nxt
        prev.nxt, nxt.prev = nxt, prev        


    def _move_to_front(self, node: Node):
        # Unlink if already linked
        if node.prev and node.nxt:
            node.prev.nxt = node.nxt
            node.nxt.prev = node.prev

        # Insert after dummy head
        curr = self.head.nxt
        node.prev = self.head
        node.nxt = curr
        curr.prev = node
        self.head.nxt = node

    # Remove least recently used node
    def _evict(self):
        node = self.tail.prev
        if not node:
            return

        self._remove(node)
        
        