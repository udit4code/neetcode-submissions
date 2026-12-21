class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0] * n
        nge_index_map = {idx : None for idx in range(n)}
        stack = [ ]
        for idx in range(n):
            if idx == 0:
                stack.append(idx)
            else:
                while stack and temperatures[stack[-1]] < temperatures[idx]:
                    jdx = stack.pop(-1)
                    nge_index_map[jdx] = idx 
                stack.append(idx)
        print(nge_index_map)
        for idx in range(n):
            if nge_index_map[idx]:
                result[idx] = nge_index_map[idx] - idx
        return result
        