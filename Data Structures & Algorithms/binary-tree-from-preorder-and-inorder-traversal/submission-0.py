# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_val_to_index_map = { }
        for idx, val in enumerate(inorder):
            inorder_val_to_index_map[val] = idx 
        preorder_index = 0
        def construct_util(inorder_left, inorder_right):
            nonlocal preorder_index, preorder, inorder_val_to_index_map
            if inorder_left <= inorder_right:
                root_val = preorder[preorder_index]
                preorder_index += 1
                root = TreeNode(root_val)
                if inorder_left == inorder_right:
                    return root
                else:
                    mid = inorder_val_to_index_map[root_val]
                    root.left = construct_util(inorder_left, mid - 1)
                    root.right = construct_util(mid + 1, inorder_right)
                    return root
            return None
        n = len(inorder)
        return construct_util(0, n - 1)
            