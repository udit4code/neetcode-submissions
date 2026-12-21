# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root:
            preorder = [ ]
            def preorder_traversal(curr_node): # DLR
                nonlocal preorder
                if curr_node:
                    preorder.append(str(curr_node.val))
                    preorder_traversal(curr_node.left)
                    preorder_traversal(curr_node.right)
                else:
                    preorder.append("N")
                    return
            preorder_traversal(root)
            data = ",".join(preorder)
            print(f"data : {data}")
            return data
        return ""
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data:
            data = data.split(",")
            print(f"split data : {data}")
            curr_idx = 0
            def construct_via_preorder():
                nonlocal curr_idx, data
                if curr_idx >= len(data):
                    return None
                if data[curr_idx] != "N":
                    node = TreeNode(int(data[curr_idx]))
                    curr_idx += 1
                    node.left = construct_via_preorder()
                    node.right = construct_via_preorder()
                    return node
                else:
                    curr_idx += 1
                    return None
            return construct_via_preorder()
        return None