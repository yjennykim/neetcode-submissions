class Node:
    def __init__(self): 
        self.children = {} 
        self.end = False 
    
class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        node = self.root
        for i in range(len(word)): 
            ch = word[i]
            if ch not in node.children: 
                node.children[ch] = Node()
            node = node.children[ch]
            if i == len(word) - 1:
                node.end = True

    def search(self, word: str) -> bool:
        node = self.traverse(word)
        if node is None: return False
        return node.end
        
    def startsWith(self, prefix: str) -> bool:
        node = self.traverse(prefix)
        return node is not None

    def traverse(self, word: str) -> Node:
        node = self.root
        for ch in word:
            node = node.children.get(ch)
            if node is None:
                return None
        
        return node