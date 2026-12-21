class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        n = len(s)
        right = n - 1
        def check_if_alphanumeric(ch):
            if ord('A') <= ord(ch) <= ord('Z'):
                return True
            if ord('a') <= ord(ch) <= ord('z'):
                return True
            if ord('0') <= ord(ch) <= ord('9'):
                return True
            return False
        while left < right:
            # Skip non-alphanumeric characters
            while left < right and not check_if_alphanumeric(s[left]):
                left += 1
            while left < right and not check_if_alphanumeric(s[right]):
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True