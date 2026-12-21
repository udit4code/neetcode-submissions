from collections import deque

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        return self.generateParenthesis_via_bfs(n)

    def generateParenthesis_via_bfs(self, n: int) -> List[str]:
        # Enumeration 
        Q = deque()
        Q.append(("", 0, 0))  # (current_string, open_count, close_count)
        result = []

        while Q:
            curr_string, open_count, close_count = Q.popleft()

            if open_count == n and close_count == n:
                result.append(curr_string)
                continue

            if open_count < n:
                Q.append((curr_string + "(", open_count + 1, close_count))

            if close_count < open_count:
                Q.append((curr_string + ")", open_count, close_count + 1))

        return result

        