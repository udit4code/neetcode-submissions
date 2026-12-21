# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def postorder_util(curr_node):
            if curr_node:
                postorder_util(curr_node.left)
                postorder_util(curr_node.right)
                temp = curr_node.left
                curr_node.left = curr_node.right
                curr_node.right = temp
        postorder_util(root)
        return root