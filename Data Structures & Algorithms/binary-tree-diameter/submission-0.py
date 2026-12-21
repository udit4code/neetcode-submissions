# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter_node_count = 0
        def compute(curr_node):
            nonlocal diameter_node_count
            # Returns length of the longest path from curr_node to a leaf in its subtree
            if curr_node:
                from_left = compute(curr_node.left)
                from_right = compute(curr_node.right)
                across = from_left + 1 + from_right
                diameter_node_count = max(diameter_node_count, from_left + 1, from_right + 1, across)
                return max(from_left, from_right) + 1
            return 0
        if root:
            compute(root)
            return diameter_node_count - 1
        return 0