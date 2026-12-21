class Solution:
    def isValid(self, s: str) -> bool:
        stack = [ ]
        for ch in s:
            if ch == '{' or ch == '(' or ch == '[':
                stack.append(ch)
            else:
                if stack:
                    if ch == '}' and stack[-1] != '{':
                        return False
                    if ch == ')' and stack[-1] != '(':
                        return False
                    if ch == ']' and stack[-1] != '[':
                        return False
                    stack.pop(-1)
                else:
                    return False
        return True if not stack else False