class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        def get_cell_encoding(row_id, col_id):
            nonlocal m, n
            return row_id * n + col_id
        def get_cell_coordinates(encoding):
            nonlocal m, n
            return encoding // n, encoding % n
        # Step 1 : Form the Graph
        graph = { }
        indegree = { }
        for row_id in range(m):
            for col_id in range(n):
                curr_encoding = get_cell_encoding(row_id, col_id)
                if curr_encoding not in graph:
                    graph[curr_encoding] = [ ]
                    indegree[curr_encoding] = 0
                for k in range(4):
                    next_row_id = row_id + dx[k]
                    next_col_id = col_id + dy[k]
                    if 0 <= next_row_id < m and 0 <= next_col_id < n:
                        if matrix[next_row_id][next_col_id] > matrix[row_id][col_id]:
                            next_encoding = get_cell_encoding(next_row_id, next_col_id)
                            if next_encoding not in graph:
                                graph[next_encoding] = [ ]
                                indegree[next_encoding] = 0
                            graph[curr_encoding].append(next_encoding)
                            indegree[next_encoding] += 1
        print(f"graph : {graph}")
        print(f"indegree : {indegree}")
        # Step 2 : Apply Kahn's Topological Sort Algorithm layer-by-layer
        Q = deque([ ])
        max_level = -1
        for node in indegree.keys():
            if indegree[node] == 0:
                Q.append((node, 1))
        visited = set([ ])
        while Q:
            curr_node, curr_level = Q.popleft()
            visited.add(curr_node)
            max_level = max(max_level, curr_level)
            for next_node in graph[curr_node]:
                if next_node not in visited: 
                    indegree[next_node] -= 1
                    if indegree[next_node] == 0:
                        Q.append((next_node, curr_level + 1))
        return max_level

