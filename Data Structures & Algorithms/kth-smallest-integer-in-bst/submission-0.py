# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def get_inorder(self, root):
        if root:
            inorder = [ ]
            from_left = self.get_inorder(root.left)
            inorder.extend(from_left)
            inorder.extend([root.val])
            from_right = self.get_inorder(root.right)
            inorder.extend(from_right)
            return inorder
        return [ ]

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        inorder = self.get_inorder(root)
        print(f"inorder : {inorder}")
        result = 0
        return inorder[k - 1]