# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_path_sum = -float("inf")
        def postorder_util(curr_node):
            # Returns max path_sum from curr_node to any node in the subtree
            nonlocal max_path_sum
            if curr_node:
                from_left = postorder_util(curr_node.left)
                from_right = postorder_util(curr_node.right)
                print(f"For node {curr_node.val}, from_left : {from_left} and from_right : {from_right}")
                across = from_left + curr_node.val + from_right
                max_path_sum = max(max_path_sum, max(from_left, from_right) + curr_node.val, across, curr_node.val)
                return max(max(from_left, from_right) + curr_node.val, curr_node.val)
            return 0
        postorder_util(root)
        return max_path_sum