# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Note : Comparing Only curr_node with its local children may not be enough
        # Eg : 
        def check(curr_node):
            # Returns True, min_from_subtree, max_from_subtree if the subtree rooted at curr_node is BST else False, min_from_subtree, max_from_subtree
            if curr_node:
                check_left, min_from_left, max_from_left = check(curr_node.left)
                check_right, min_from_right, max_from_right = check(curr_node.right)
                min_from_subtree = min(min_from_left, curr_node.val, min_from_right)
                max_from_subtree = max(max_from_left, curr_node.val, max_from_right)
                if max_from_left < curr_node.val and curr_node.val < min_from_right:
                    if check_left and check_right:
                        return True, min_from_subtree, max_from_subtree
                return False, min_from_subtree, max_from_subtree
            return True, float('inf'), -float('inf')
        result, _, _ = check(root)
        return result