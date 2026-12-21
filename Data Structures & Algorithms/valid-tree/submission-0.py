class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {u : [ ] for u in range(n)} # undirected graph
        # What is a Tree ? A connected and acyclic graph
        # To disprove that it is a tree, either we should that it has a cycle, or it is disconnected
        visited = {u: False for u in range(n)} # visited[u] = True means u is now part of dfs stack 
        parent = {u: -1 for u in range(n)} 
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        # Check 1 : Check whether there exists a cycle. 
        cycle_detected = False
        stack = [ ]
        src = 0
        stack.append(src)
        visited[src] = True
        while stack:
            curr_node = stack.pop(-1)
            for next_node in graph[curr_node]:
                if not visited[next_node]:
                    visited[next_node] = True
                    parent[next_node] = curr_node
                    stack.append(next_node)
                else:
                    # if next_node is visited, then, we have detected a cycle if its parent is not curr_node.
                    if parent[curr_node] != next_node:
                        cycle_detected = True
                        print(f"cycle detected from {curr_node} to {next_node}")
                        break
            if cycle_detected:
                break
        if cycle_detected:
            return False # Means, it is not a tree
        # Check 2 : Check if it is disconnected even after complete dfs traversal
        for u in range(n):
            if not visited[u]:
                return False # as u is not yet explored after completion of dfs, then, it means u is disconnected
        return True 
        