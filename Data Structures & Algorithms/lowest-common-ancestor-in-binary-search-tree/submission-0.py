# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root:
            if root.val == p.val:
                return root
            if root.val == q.val:
                return root
            from_left = self.lowestCommonAncestor(root.left, p, q)
            from_right = self.lowestCommonAncestor(root.right, p, q)
            if from_left and from_right:
                return root
            if from_left and not from_right:
                return from_left
            if from_right and not from_left:
                return from_right
        return None