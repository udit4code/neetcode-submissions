class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_len = 0
        candidate = ""
        n = len(s)
        for idx in range(0, n , 1):
            # Case 1 : when palindrome is of odd length, with s[idx] as centre
            print(f"\nidx : {idx}")
            left = idx - 1
            right = idx + 1
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            # Undo the last update of pointers
            left += 1
            right -= 1
            odd_palindrome = s[left : right + 1]
            print(f"odd_palindrome : {odd_palindrome}")
            if len(odd_palindrome) > max_len:
                max_len = len(odd_palindrome)
                candidate = odd_palindrome
            # Case 2 : when palindrom is of even length, with no centre
            left = idx - 1
            right = idx
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            # Undo the last update of pointers
            left += 1
            right -= 1
            even_palindrome = s[left : right + 1]
            print(f"even_palindrome : {even_palindrome}")
            if len(even_palindrome) > max_len:
                max_len = len(even_palindrome)
                candidate = even_palindrome
        return candidate
        