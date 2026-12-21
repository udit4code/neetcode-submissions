class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        t_freq_map = { }
        for ch in t:
            if ch not in t_freq_map:
                t_freq_map[ch] = 1
            else:
                t_freq_map[ch] += 1
        if len(s) == len(t):
            sorted_key_s = "".join(sorted([ch for ch in s]))
            sorted_key_t = "".join(sorted([ch for ch in t]))
            if sorted_key_s == sorted_key_t:
                return s
            return ""
        
        # A Valid window substring is one where freq of every ch in s within that substring is equal to freq of ch in t
        s_freq_map = {ch : 0 for ch in t} # Freq of every char of t in s
        w_end = 0
        w_start = 0
        valid_char_count = 0 # Keeps track of number of valid chars of t that we have found in s so far
        min_window_len = sys.maxsize 
        min_window_start = 0
        while w_end < len(s):
            if s[w_end] not in s_freq_map:
                w_end += 1
            else:
                s_freq_map[s[w_end]] += 1

                if s_freq_map[s[w_end]] <= t_freq_map[s[w_end]]:
                    valid_char_count += 1
                
                # Now, if we have found as many valid chars in s as in t, then we try to shrink the window
                while valid_char_count == len(t):
                    if w_end - w_start + 1 < min_window_len:
                        print(f"{s[w_start : w_end + 1]}")
                        min_window_len = w_end - w_start + 1
                        min_window_start = w_start
                    
                    if s[w_start] in s_freq_map:
                        s_freq_map[s[w_start]] -= 1
                        if s_freq_map[s[w_start]] < t_freq_map[s[w_start]]:
                            valid_char_count -= 1
                        w_start += 1
                    else:
                        w_start += 1
                w_end += 1
        if min_window_len == sys.maxsize:
            return ""
        return s[min_window_start : min_window_start + min_window_len]

