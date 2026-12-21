class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window_map = {}
        w_start = 0
        max_len = 0

        for w_end in range(len(s)):
            if s[w_end] in window_map and window_map[s[w_end]] >= w_start:
                # move start to right of last occurrence
                w_start = window_map[s[w_end]] + 1
            window_map[s[w_end]] = w_end
            max_len = max(max_len, w_end - w_start + 1)

        return max_len