# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        max_depth = 0
        def pre_order_traversal(curr_node, curr_depth):
            nonlocal max_depth
            if curr_node:
                max_depth = max(max_depth, curr_depth)
                pre_order_traversal(curr_node.left, curr_depth + 1)
                pre_order_traversal(curr_node.right, curr_depth + 1)
        if root:
            pre_order_traversal(root, 1)
        return max_depth