# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def print_list(self, head):
        if head:
            node_vals = [ ]
            curr_node = head
            while curr_node:
                node_vals.append(curr_node.val)
                curr_node = curr_node.next
            print(f"node_vals : {node_vals}")

    def reverse_recursively(self, head):
        if head:
            if not head.next:
                return head
            else:
                new_head = self.reverse_recursively(head.next)
                head.next.next = head
                head.next = None
                self.print_list(new_head)
                return new_head
        return head

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head:
            return self.reverse_recursively(head)
        return None