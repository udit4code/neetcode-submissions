class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        cache = { }
        def compute(idx, jdx):
            # idx is pointer for s and jdx is pointer for t
            nonlocal s, t, cache
            if jdx >= len(t): # if t is exhausted, then, it means we have found a matching subsequence in s for t
                return 1
            if idx >= len(s):
                return 0 # Why ? Because s is exhausted but t is not yet exhausted -> So, no matching string !
            if (idx, jdx) not in cache:
                if s[idx] == t[jdx]:
                    case_1 = compute(idx + 1, jdx) # Either we don't consume ch of t and just forward pointer of s (i.e, we skip the matching ch for t)
                    case_2 = compute(idx + 1, jdx + 1) # Or, we consume matching ch of t and forward ptr of s
                    cache[(idx, jdx)] = case_1 + case_2
                else:
                    # in case of a mismatch of ch, we have only 1 choice : forward pointer of s hoping that in future we find some match for ch in t
                    cache[(idx, jdx)] = compute(idx + 1, jdx)
            return cache[(idx, jdx)]
        return compute(0, 0)
