class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        def compute_edit_distance(idx, jdx):
            # Returns edit distance from word1[0 : idx] to word2[0 : jdx]
            nonlocal word1, word2
            if idx >= len(word1):
                insertions_needed = len(word2) - jdx
                return insertions_needed
            if jdx >= len(word2):
                deletions_needed = len(word1) - idx
                return deletions_needed
            # idx is pointer for word1 and jdx is pointer for word2
            if word1[idx] == word2[jdx]:
                return compute_edit_distance(idx + 1, jdx + 1)
            else:
                # We have 3 choices
                replace = 1 + compute_edit_distance(idx + 1, jdx + 1)
                delete = 1 + compute_edit_distance(idx + 1, jdx)
                insert = 1 + compute_edit_distance(idx, jdx + 1)
                return min(replace, delete, insert)
        
        return compute_edit_distance(0, 0)
        