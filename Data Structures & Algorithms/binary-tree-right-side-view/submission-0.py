# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root:
            Q = deque([ ])
            Q.append(root)
            result = [ ]
            while Q:
                qlen = len(Q)
                for q_idx in range(qlen):
                    curr_node = Q.popleft()
                    if q_idx == qlen - 1:
                        result.append(curr_node.val)
                    if curr_node.left:
                        Q.append(curr_node.left)
                    if curr_node.right:
                        Q.append(curr_node.right)
            return result
        return [ ]