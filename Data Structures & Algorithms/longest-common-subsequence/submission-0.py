class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        cache = { }
        def get_lcs(idx_1, idx_2):
            nonlocal text1, text2, cache
            if idx_1 >= len(text1):
                return 0
            if idx_2 >= len(text2):
                return 0
            if (idx_1, idx_2) not in cache:
                if text1[idx_1] == text2[idx_2]:
                    cache[(idx_1, idx_2)] = 1 + get_lcs(idx_1 + 1, idx_2 + 1)
                else:
                    ignore_text_1 = get_lcs(idx_1 + 1, idx_2)
                    ignore_text_2 = get_lcs(idx_1, idx_2 + 1)
                    cache[(idx_1, idx_2)] = max(ignore_text_1, ignore_text_2)
            return cache[(idx_1, idx_2)]
        return get_lcs(0, 0)