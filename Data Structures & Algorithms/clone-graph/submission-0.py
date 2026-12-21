"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node:
            # Step 1 : Prepare replica of each node and maintain their 1-to-1 mapping
            node_to_replica_map = { }
            def replicate_graph_via_dfs(curr_node):
                nonlocal node_to_replica_map
                # node_to_replica_map serves as visited 
                node_to_replica_map[curr_node] = Node(curr_node.val)
                for next_node in curr_node.neighbors:
                    if next_node not in node_to_replica_map.keys():
                        replicate_graph_via_dfs(next_node)
            replicate_graph_via_dfs(node)
            print(f"keys of node_to_replica_map : {[key.val for key in node_to_replica_map.keys()]}")
            # Step 2 : Now, connect the links of replicas
            visited = set([ ])
            def connect_replica_links_via_dfs(curr_node):
                nonlocal node_to_replica_map, visited
                # mark curr_node as visited
                visited.add(curr_node) 
                for next_node in curr_node.neighbors:
                    node_to_replica_map[curr_node].neighbors.append(node_to_replica_map[next_node])
                # process neighbors of curr_node and modify links wherever possible
                for next_node in curr_node.neighbors:
                    if next_node not in visited:
                        connect_replica_links_via_dfs(next_node)
            connect_replica_links_via_dfs(node)
            return node_to_replica_map[node]
        return None
            