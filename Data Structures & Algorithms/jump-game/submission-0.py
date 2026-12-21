class Solution:
    def canJump(self, nums: List[int]) -> bool:
        graph = { }
        for idx, max_jump in enumerate(nums):
            curr_node = idx
            if curr_node not in graph:
                graph[curr_node] = [ ]
            for next_node in range(curr_node + 1, curr_node + max_jump + 1, 1):
                if next_node not in graph:
                    graph[next_node] = [ ]
                graph[curr_node].append(next_node)
        print(f"graph : {graph}")
        source = 0
        n = len(nums)
        destination = n - 1
        visited = set([ ])
        def check_via_dfs(curr_node):
            nonlocal graph, visited, destination
            visited.add(curr_node)
            if curr_node == destination:
                return True
            for next_node in graph[curr_node]:
                if next_node not in visited:
                    check = check_via_dfs(next_node)
                    if check:
                        return True
            return False
        return check_via_dfs(source)
