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
        node = self.root
        for i in range(len(word)): 
            ch = word[i]
            if ch not in node.children: 
                return False
            node = node.children[ch]
            if i == len(word) - 1:
                return node.end
        return False 

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for i in range(len(prefix)): 
            ch = prefix[i]
            if ch not in node.children: 
                return False
            node = node.children[ch]
        return True