class Solution:


    def letterCombinations(self, digits: str) -> List[str]:
        index_map = { }
        index_map["1"] = ""
        index_map["2"] = "abc"
        index_map["3"] = "def"
        index_map["4"] = "ghi"
        index_map["5"] = "jkl"
        index_map["6"] = "mno"
        index_map["7"] = "pqrs"
        index_map["8"] = "tuv"
        index_map["9"] = "wxyz"

        results = [ ]
        def build_by_backtracking(so_far, idx):
            nonlocal index_map
            if idx >= len(digits):
                combo = "".join(so_far)
                results.append(combo)
                return
            else:
                for ch in index_map[digits[idx]]:
                    so_far.append(ch)
                    build_by_backtracking(so_far, idx + 1)
                    so_far.pop()
        if len(digits):
            build_by_backtracking([ ], 0)
        return results