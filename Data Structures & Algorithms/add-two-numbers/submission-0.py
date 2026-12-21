# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1 and not l2:
            return l1
        if l2 and not l1:
            return l1
        if l1 and l2:
            first_ptr = l1
            second_ptr = l2
            carry_val = 0
            dummy_head = ListNode(-1)
            curr_ptr = dummy_head
            while first_ptr and second_ptr:
                sum_val = first_ptr.val + second_ptr.val + carry_val
                first_ptr = first_ptr.next
                second_ptr = second_ptr.next
                carry_val = sum_val // 10
                output_val = sum_val % 10
                new_node = ListNode(output_val)
                curr_ptr.next = new_node
                curr_ptr = curr_ptr.next
            while first_ptr:
                sum_val = first_ptr.val + carry_val
                first_ptr = first_ptr.next
                print(f"sum_val : {sum_val}")
                carry_val = sum_val // 10
                output_val = sum_val % 10
                new_node = ListNode(output_val)
                curr_ptr.next = new_node
                curr_ptr = curr_ptr.next
            while second_ptr:
                sum_val = second_ptr.val + carry_val
                second_ptr = second_ptr.next
                print(f"sum_val : {sum_val}")
                carry_val = sum_val // 10
                output_val = sum_val % 10
                new_node = ListNode(output_val)
                curr_ptr.next = new_node
                curr_ptr = curr_ptr.next
            if carry_val > 0:
                new_node = ListNode(carry_val)
                curr_ptr.next = new_node
                curr_ptr = curr_ptr.next
            return dummy_head.next
        return None