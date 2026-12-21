class TrieNode:
    def __init__(self):
        self.children = { }
        self.is_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def add_word(self, word):
        curr_node = self.root
        for ch in word:
            if ch not in curr_node.children:
                curr_node.children[ch] = TrieNode()
            curr_node = curr_node.children[ch]
        curr_node.is_word = True

    def search(self, word, start, end):
        # Returns True if word[start : end + 1] is found in Trie
        curr_node = self.root
        for idx in range(start, end + 1):
            if word[idx] not in curr_node.children:
                return False
            curr_node = curr_node.children[word[idx]]
        return curr_node.is_word
            

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        return self.wordBreak_via_memoization_and_trie(s, wordDict)

    def wordBreak_via_memoization_and_trie(self, s: str, wordDict: List[str]) -> bool:
        trie = Trie()
        for word in wordDict:
            trie.add_word(word)
        n = len(s)
        cache = { }
        def check_if_possible(start_idx):
            nonlocal trie, n , cache
            if start_idx >= n:
                return True
            if start_idx not in cache:
                for end_idx in range(start_idx, n , 1):
                    is_present = trie.search(s, start_idx, end_idx)
                    if is_present:
                        check = check_if_possible(end_idx + 1)
                        if check:
                            cache[start_idx] = True
                            return cache[start_idx]
                cache[start_idx] = False
            return cache[start_idx]
        return check_if_possible(0)


    def wordBreak_via_memoization(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        sequence_so_far = [ ]
        cache = { }
        def check_if_possible(start_idx):
            nonlocal word_set, n , sequence_so_far, cache
            if start_idx >= n:
                # print(f"sequence_so_far : {sequence_so_far}")
                return True
            if start_idx not in cache:
                for end_idx in range(start_idx, n , 1):
                    first_part = (s[start_idx : end_idx + 1])
                    if first_part in word_set:
                        sequence_so_far.append(first_part)
                        check = check_if_possible(end_idx + 1)
                        if check:
                            cache[start_idx] = True
                            return cache[start_idx]
                        sequence_so_far.pop(-1)
                cache[start_idx] = False
            return cache[start_idx]
        return check_if_possible(0)