class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            freq_map = { }
            for ch in s:
                if ch not in freq_map:
                    freq_map[ch] = 1
                else:
                    freq_map[ch] += 1
            for ch in t:
                if ch not in freq_map:
                    return False
                freq_map[ch] -= 1
                if freq_map[ch] == 0:
                    freq_map.pop(ch)
            return len(freq_map) == 0
        return False