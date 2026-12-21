from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = { }
        indegree = { }
        for word in words:
            for ch in word:
                graph[ch] = [ ]
                indegree[ch] = 0
        # Construct graph from dictionary
        n = len(words)
        for w_idx in range(n - 1): # go from left to right, till w_idx = n - 2
            min_len = min(len(words[w_idx]), len(words[w_idx + 1]))
            # if lowest common prefix match and left word at w_idx is longer than right word at w_idx + 1, then, it is invalid
            if len(words[w_idx]) > len(words[w_idx + 1]) and words[w_idx][0 : min_len] == words[w_idx + 1][0 : min_len]:
                return ""
            jdx = 0
            kdx = 0
            while jdx < len(words[w_idx]) and kdx < len(words[w_idx + 1]):
                if words[w_idx][jdx] == words[w_idx + 1][kdx]:
                    jdx += 1
                    kdx += 1
                else:
                    before_ch = words[w_idx][jdx]
                    after_ch = words[w_idx + 1][kdx]
                    graph[before_ch].append(after_ch)
                    indegree[after_ch] += 1
                    break
        print(f"graph : {graph}")
        print(f"indegree : {indegree}")
        order = [ ]
        Q = deque([ ])
        for ch in indegree:
            if indegree[ch] == 0:
                Q.append(ch)
        while Q:
            curr_node = Q.popleft()
            order.append(curr_node)
            for next_node in graph[curr_node]:
                indegree[next_node] -= 1
                if indegree[next_node] == 0:
                    Q.append(next_node)
        if len(order) == len(indegree):
            return "".join(order)
        return ""