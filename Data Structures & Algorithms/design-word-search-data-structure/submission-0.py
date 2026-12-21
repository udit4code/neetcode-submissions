class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.word = ""

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        curr_node = self.root
        for ch in word:
            ch_key = ord(ch) - ord('a')
            if not curr_node.children[ch_key]:
                curr_node.children[ch_key] = TrieNode()
            curr_node = curr_node.children[ch_key]
        curr_node.word = word

    def search(self, word):
        def search_util(curr_node, index, word):
            if index >= len(word):
                return len(curr_node.word) > 0
            else:
                if word[index] == ".":
                    for ch_key in range(0, 26):
                        if curr_node.children[ch_key]:
                            check = search_util(curr_node.children[ch_key], index + 1, word)
                            if check:
                                return True
                    return False
                else:
                    ch_key = ord(word[index]) - ord('a')
                    if curr_node.children[ch_key]:
                        check = search_util(curr_node.children[ch_key], index + 1, word)
                        if check:
                            return True
                    return False
            return False
        return search_util(self.root, 0, word)


class WordDictionary:

    def __init__(self):
        self.trie = Trie()
        
    def addWord(self, word: str) -> None:
        self.trie.insert(word)

    def search(self, word: str) -> bool:
        return self.trie.search(word)
        
