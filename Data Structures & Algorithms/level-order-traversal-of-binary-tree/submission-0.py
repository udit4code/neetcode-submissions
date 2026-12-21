# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        nodes = [ ]
        if root:
            Q = deque([ ])
            Q.append((root, 0))
            level_to_nodes_map = { }
            while Q:
                curr_node, curr_level = Q.popleft()
                if curr_level not in level_to_nodes_map:
                    level_to_nodes_map[curr_level] = [ ]
                level_to_nodes_map[curr_level].append(curr_node.val)
                if curr_node.left:
                    Q.append((curr_node.left, curr_level + 1))
                if curr_node.right:
                    Q.append((curr_node.right, curr_level + 1))
            for level in level_to_nodes_map.keys():
                nodes.append(level_to_nodes_map[level])
            return nodes
        return nodes
            