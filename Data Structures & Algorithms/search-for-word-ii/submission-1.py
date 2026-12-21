from collections import deque

class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.word = ""

class Trie:
    def __init__(self, words, board):
        self.root = TrieNode()
        for word in words:
            self.add_word(word)
        self.board = board
        self.m = len(self.board)
        self.n = len(self.board[0])
        self.dx = [-1, 0, 0, 1]
        self.dy = [0, 1, -1, 0]
    
    def add_word(self, word):
        curr_node = self.root
        for ch in word:
            ch_key = ord(ch) - ord('a')
            if not curr_node.children[ch_key]:
                curr_node.children[ch_key] = TrieNode()
            curr_node = curr_node.children[ch_key]
        curr_node.word = word

    def collect_words(self):
        word_collection = [ ]
        for row_id in range(self.m):
            for col_id in range(self.n):
                collected_words = self.collect_words_via_dfs(row_id, col_id)
                word_collection.extend(collected_words)
        return list(set(word_collection))


    def collect_words_via_dfs(self, row_id, col_id):
        '''
            Returns List of all words that can be searched from cell (row_id, col_id)
        '''
        visited = set([ ])
        result = [ ]
        def dfs(curr_row_id, curr_col_id, curr_node):
            nonlocal visited, result
            ch = self.board[curr_row_id][curr_col_id]
            ch_key = ord(ch) - ord('a')
            curr_node = curr_node.children[ch_key]
            if curr_node:
                if curr_node.word:
                    result.append(curr_node.word)
                visited.add((curr_row_id, curr_col_id))  # mark visited
                for k in range(4):
                    next_row_id = curr_row_id + self.dx[k]
                    next_col_id = curr_col_id + self.dy[k]
                    if 0 <= next_row_id < self.m and 0 <= next_col_id < self.n and (next_row_id, next_col_id) not in visited:
                        dfs(next_row_id, next_col_id, curr_node)
                visited.remove((curr_row_id, curr_col_id))
        dfs(row_id, col_id, self.root)
        return result




class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie(words, board)
        return trie.collect_words()
        

