# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def print_list(self, head):
        if head:
            curr_node = head
            list_node_vals = [ ]
            while curr_node:
                list_node_vals.append(curr_node.val)
                curr_node = curr_node.next
            print(f"list : {list_node_vals}")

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

    def reorderList(self, head: Optional[ListNode]) -> None:
        if head:
            if not head.next:
                return None # only 1 node
            else:
                # Step 1 : Split the node into 2 halves
                slow_ptr = head
                fast_ptr = head
                prev_of_slow_ptr = None
                while fast_ptr and fast_ptr.next:
                    prev_of_slow_ptr = slow_ptr
                    slow_ptr = slow_ptr.next
                    fast_ptr = fast_ptr.next
                    fast_ptr = fast_ptr.next
                second_list_head = prev_of_slow_ptr.next
                prev_of_slow_ptr.next = None
                # Step 2 : Reverse the 2nd list
                second_list_head = self.reverse(second_list_head)
                # self.print_list(head)
                # self.print_list(second_list_head)
                # Step 3 : Stitch the 2 lists
                turn_id = 0
                first_ptr = head
                second_ptr = second_list_head
                dummy_head = ListNode(-1)
                curr_ptr = dummy_head
                while first_ptr and second_ptr:
                    if turn_id % 2 == 0:
                        temp = first_ptr.next
                        curr_ptr.next = first_ptr
                        first_ptr.next = None
                        first_ptr = temp
                    else:
                        temp = second_ptr.next
                        curr_ptr.next = second_ptr
                        second_ptr.next = None
                        second_ptr = temp
                    curr_ptr = curr_ptr.next
                    turn_id = (turn_id + 1) % 2
                while second_ptr:
                    temp = second_ptr.next
                    curr_ptr.next = second_ptr
                    second_ptr.next = None
                    second_ptr = temp
                    curr_ptr = curr_ptr.next
                
                # self.print_list(dummy_head)
                head = dummy_head.next 
        return None