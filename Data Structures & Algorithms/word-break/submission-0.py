class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        sequence_so_far = [ ]
        cache = { }
        def check_if_possible(start_idx):
            nonlocal word_set, n , sequence_so_far, cache
            if start_idx >= n:
                print(f"sequence_so_far : {sequence_so_far}")
                return True
            if start_idx not in cache:
                for end_idx in range(start_idx, n , 1):
                    first_part = (s[start_idx : end_idx + 1])
                    if first_part in word_set:
                        sequence_so_far.append(first_part)
                        check = check_if_possible(end_idx + 1)
                        if check:
                            cache[start_idx] = True
                            return cache[start_idx]
                        sequence_so_far.pop(-1)
                cache[start_idx] = False
            return cache[start_idx]
        return check_if_possible(0)