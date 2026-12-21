class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        encoding_set = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26"}
        cache = { }
        def f(idx):
            nonlocal n, s, encoding_set, cache
            # Base case : 
            if idx >= n:
                return 1
            if s[idx] == '0':  # '0' cannot be decoded alone
                return 0
            if idx not in cache:
                # Case 1 : s[i : ] = s[i : i + 1] + s[i + 1 : ]
                case_1 = 0
                if s[idx : idx + 1] in encoding_set:
                    case_1 = 1 * f(idx + 1)
                # Case 2 : s[i : ] = s[i : i + 2] + s[i + 2 : ]
                case_2 = 0
                if idx + 1 < n and s[idx : idx + 2] in encoding_set:
                    case_2 = 1 * f(idx + 2)
                cache[idx] = case_1 + case_2
                # print(f"from {s[idx : ]}, we have {cache[idx]}")
            return cache[idx]
        return f(0)
        