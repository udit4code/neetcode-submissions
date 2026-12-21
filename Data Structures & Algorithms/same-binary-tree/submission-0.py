# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def check_util(curr_node_1, curr_node_2):
            if curr_node_1 and curr_node_2:
                if curr_node_1.val == curr_node_2.val:
                    check_left_subtrees = check_util(curr_node_1.left, curr_node_2.left)
                    if not check_left_subtrees:
                        return False
                    check_right_subtrees = check_util(curr_node_1.right, curr_node_2.right)
                    if not check_right_subtrees:
                        return False
                    return True
                else:
                    return False
            elif curr_node_1 and not curr_node_2:
                return False
            elif curr_node_2 and not curr_node_1:
                return False
            else:
                return True # if both are None
        return check_util(p, q)