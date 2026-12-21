class Solution:
    def isMatch(self, string: str, pattern: str) -> bool:
        cache = { }
        def check(idx, jdx):
            nonlocal cache, string, pattern 
            # idx is pointer for string, jdx is pointer for pattern
            if jdx >= len(pattern): 
                # if pattern is exhausted, return True if string is also exhausted
                return idx >= len(string)
            if (idx, jdx) not in cache:
                # Check if string[idx] == pattern[jdx] if pattern[jdx].isalpha() or skip if pattern[jdx] == '.'
                first_match = idx < len(string) and (pattern[jdx] == string[idx] or pattern[jdx] == '.')
                # Check if pattern[jdx + 1] == '*'. If so, there are 2 cases
                if jdx + 1 < len(pattern) and pattern[jdx + 1] == '*':
                    # Case 1 : Zero matches of pattern[jdx] with string[idx] -> So, we can skip comparison with pattern[jdx] = check(idx, jdx + 2)
                    case_1 = check(idx, jdx + 2)
                    # Case 2 : 1 or more matches of pattern[jdx] with string[idx] and beyond -> So, check(idx + 1, jdx)
                    case_2 = first_match and check(idx + 1, jdx)
                    cache[(idx, jdx)] = (case_1 or case_2)
                else:
                    # If pattern[jdx + 1] is not '*', then, proceed with regular checking
                    cache[(idx, jdx)] = first_match and check(idx + 1, jdx + 1)
            return cache[(idx, jdx)]
        return check(0, 0)