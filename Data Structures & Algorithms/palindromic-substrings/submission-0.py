class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        cache = { }
        def check_if_palindrome(left, right):
            nonlocal cache
            if left <= right:
                if left == right:
                    cache[(left, right)] = True
                elif left + 1 == right:
                    cache[(left, right)] = (s[left] == s[right])
                else:
                    if s[left] == s[right]:
                        cache[(left, right)] = check_if_palindrome(left + 1, right - 1)
                    else:
                        cache[(left, right)] = False
                return cache[(left, right)]
            return False
        palindromic_substring_count = 0
        for s_len in range(1, n + 1, 1):
            for start in range(0, n - s_len + 1, 1):
                end = start + s_len - 1
                if check_if_palindrome(start, end):
                    palindromic_substring_count += 1
        return palindromic_substring_count