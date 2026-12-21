# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # We need to maintain the length of the maximum node from root to a given node.
        # If the max_node is greater than given_node, then, given_node is not a good_node
        # Otherwise, it is a good node
        if root:
            Q = deque([ ])
            good_node_count = 0
            Q.append((root, root.val)) # (curr_node, max_node so far)
            while Q:
                curr_node, max_node_val_so_far = Q.popleft()
                if curr_node.val >= max_node_val_so_far:
                    good_node_count += 1
                if curr_node.left:
                    Q.append((curr_node.left, max(max_node_val_so_far, curr_node.left.val)))
                if curr_node.right:
                    Q.append((curr_node.right, max(max_node_val_so_far, curr_node.right.val)))
            return good_node_count
        return 0