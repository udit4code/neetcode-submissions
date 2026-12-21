# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root:
            def check_util(curr_node):
                if curr_node: # if Non-Null Node
                    left_check, left_height = check_util(curr_node.left)
                    right_check, right_height = check_util(curr_node.right)
                    curr_height = max(left_height, right_height) + 1
                    if left_check and right_check:
                        diff = left_height - right_height
                        if diff in set([-1, 0, 1]):
                            return True, curr_height
                    return False, curr_height
                return True, -1 # in case of Null/None Node
            check, _ = check_util(root)
            return check
        return True