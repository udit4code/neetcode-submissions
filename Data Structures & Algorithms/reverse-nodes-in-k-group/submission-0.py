# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head):
        if head:
            curr_node = head
            prev_of_curr_node = None
            while curr_node:
                temp = curr_node.next
                curr_node.next = prev_of_curr_node
                prev_of_curr_node = curr_node
                curr_node = temp
            head = prev_of_curr_node
            return head
        return None

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head:
            # Step 1 : extract k nodes from head as first_part
            count = 0
            prev_of_curr_node = None
            curr_node = head
            first_part_head = head
            while curr_node and count < k:
                count += 1
                prev_of_curr_node = curr_node
                curr_node = curr_node.next
            prev_of_curr_node.next = None
            # Step 2 : reverse the first_part with k nodes
            # Eg : [1->2->3->4->5], h = 1 => 3->2->1 , with new_head pointing to 3, and head still pointing to 1
            if count >= k:
                new_head = self.reverse(head)
                ptr_to_remaining = self.reverseKGroup(curr_node, k)
                head.next = ptr_to_remaining
                return new_head
            else:
                return head
        return None
            
            