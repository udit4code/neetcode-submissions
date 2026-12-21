class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        w_start = 0
        w_end = 0
        freq_map = { }
        # We allow at most k replacements
        max_len = 0
        max_freq = 0
        while w_end < len(s):
            if s[w_end] not in freq_map:
                freq_map[s[w_end]] = 1
            else:
                freq_map[s[w_end]] += 1
            max_freq = max(max_freq,freq_map[s[w_end]])
            # Shrink the window by advancing w_start so that the window can have at most k replacements
            while w_end - w_start + 1 > max_freq + k: 
                freq_map[s[w_start]] -= 1
                if freq_map[s[w_start]] == 0:
                    freq_map.pop(s[w_start])
                w_start += 1
            max_len = max(max_len, w_end - w_start + 1)
            w_end += 1
        return max_len