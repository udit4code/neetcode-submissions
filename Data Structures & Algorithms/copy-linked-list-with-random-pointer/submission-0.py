"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head:
            # Step 1 : Make the replica of each node and maintain a map
            node_to_replica_map = { }
            curr_node = head
            while curr_node:
                new_node = Node(curr_node.val)
                node_to_replica_map[curr_node] = new_node
                curr_node = curr_node.next
            # Step 2 : Establish links between replica nodes
            curr_node = head
            while curr_node:
                if curr_node.next:
                    node_to_replica_map[curr_node].next = node_to_replica_map[curr_node.next]
                if curr_node.random:
                    node_to_replica_map[curr_node].random = node_to_replica_map[curr_node.random]
                curr_node = curr_node.next
            return node_to_replica_map[head]
        return None
            
        