from collections import deque

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        return self.generateParentheses_via_backtracking(n)

    def generateParentheses_via_backtracking(self, n : int) -> List[str]:
        bracket_builder = [ ]
        result = [ ]
        def construct(open_braces, closed_braces):
            nonlocal bracket_builder, n, result
            if open_braces == n and closed_braces == n:
                bracket_expression = "".join(bracket_builder)
                result.append(bracket_expression)
                return
            if open_braces < n:
                bracket_builder.append("(")
                construct(open_braces + 1, closed_braces)
                bracket_builder.pop(-1)
            if closed_braces < open_braces:
                bracket_builder.append(")")
                construct(open_braces, closed_braces + 1)
                bracket_builder.pop(-1)
        construct(0, 0)
        return result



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

        