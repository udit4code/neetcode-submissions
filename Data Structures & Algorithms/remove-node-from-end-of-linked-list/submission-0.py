# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head:
            dummy = ListNode(-1)
            dummy.next = head
            left = dummy
            right = head
            # Step 1 : Forward right by k positions
            while k > 0:
                right = right.next
                k -= 1
            # Step 2 : Forward left and right by 1 position as long as possible.
            while right:
                left = left.next
                right = right.next
            left.next = left.next.next
            return dummy.next
        return None