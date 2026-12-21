class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_hash = [0] * 26
        for ch in s1:
            key = ord(ch) - ord('a')
            s1_hash[key] += 1
        window_hash = [0] * 26
        w_start = 0
        w_end = 0
        k = len(s1)
        while w_end < len(s2):
            w_end_key = ord(s2[w_end]) - ord('a')
            window_hash[w_end_key] += 1
            if w_end - w_start + 1 > k:
                w_start_key = ord(s2[w_start]) - ord('a')
                window_hash[w_start_key] -= 1
                w_start += 1
            if w_end - w_start + 1 == k:
                if window_hash == s1_hash:
                    print(f"{s2[w_start : w_end + 1]} {w_end - w_start + 1}")
                    return True
            w_end += 1
        return False
