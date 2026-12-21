from collections import deque

class TrieNode:
    def __init__(self):
        self.children = { }
        self.word = ""


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        current = self.root
        for ch in word:
            if ch not in current.children.keys():
                current.children[ch] = TrieNode()
            current = current.children[ch]
        current.word = word

    def search(self, word: str) -> bool:
        current = self.root
        for ch in word:
            if ch not in current.children.keys():
                return False
            current = current.children[ch]
        return current.word == word
        
    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for ch in prefix:
            if ch not in current.children.keys():
                return False
            current = current.children[ch]
        Q = deque([current])
        while Q:
            current = Q.popleft()
            if current.word:
                return True
            for ch in current.children:
                next_node = current.children[ch]
                Q.append(next_node)
        return False
        
        